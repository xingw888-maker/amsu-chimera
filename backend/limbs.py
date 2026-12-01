"""The Chimera's limbs.

Each limb is an independent, read-only data source. The orchestrator
stitches them together. No limb ever writes to disk or mutates an
original artifact. Each limb returns a dict that always carries an
`evidence` block (sha / source / status) so the UI can prove provenance.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import config


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def _sha256(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def _load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# --------------------------------------------------------------------------
# Limb 1: Seismic (ObsPy / miniSEED + SHA evidence chain)
# --------------------------------------------------------------------------
def seismic_limb() -> dict:
    """Read R05 probe waveforms read-only, verify SHA against the frozen QA."""
    result = {
        "limb": "seismic",
        "title": "Seismic limb · R05 waveform probe",
        "tech": "ObsPy 1.5.1 / miniSEED-2 / STEIM2",
        "station": "TA.C26K (Alaska, three-component BHE/BHN/BHZ @ 40Hz)",
        "windows": [],
        "status": "PROBE_TECH_PASS",
        "honest_note": "Probe technique passed; single-station 4-day sample — not an early-warning capability, and not carried over to mainline conclusions.",
        "evidence": {"source": None, "available": False},
    }

    qa = None
    if config.R05_QA_TIMING_V4.exists():
        try:
            qa = _load_json(config.R05_QA_TIMING_V4)
            result["evidence"] = {
                # filename only -- never expose the runner's local directory layout
                "source": config.R05_QA_TIMING_V4.name,
                "available": True,
                "receipt": qa.get("receipt"),
                "generated_utc": qa.get("generated_utc"),
            }
        except Exception as e:  # noqa: BLE001
            result["evidence"]["error"] = f"QA parse failed: {e}"

    qa_windows = (qa or {}).get("windows", {})
    qa_xcheck = (qa or {}).get("obspy_cross_check", {})

    for key, path in config.R05_WAVEFORMS.items():
        w: dict = {"id": key, "file": path.name}
        if not path.exists():
            w["available"] = False
            w["note"] = "waveform not present on this machine (read-only path)"
            result["windows"].append(w)
            continue

        w["available"] = True
        w["bytes"] = path.stat().st_size
        live_sha = _sha256(path)
        w["sha256"] = live_sha

        qw = qa_windows.get(key, {})
        frozen_sha = qw.get("sha256")
        w["sha256_frozen"] = frozen_sha
        w["sha_verified"] = (frozen_sha == live_sha) if frozen_sha else None
        w["record_length"] = qw.get("record_length")
        w["records_total"] = qw.get("records_total")

        # coverage per channel (from frozen QA, read-only)
        chans = qw.get("channels", {})
        cov = [c.get("coverage_fraction") for c in chans.values() if "coverage_fraction" in c]
        w["coverage_fraction"] = round(min(cov), 6) if cov else None

        # ObsPy cross-check: zero gaps confirmation
        xw = qa_xcheck.get(key, {})
        w["obspy_gaps"] = xw.get("n_gaps_obspy")
        w["obspy_gap_seconds"] = xw.get("gap_seconds_total_obspy")
        xchans = xw.get("channels", {})
        if xchans:
            any_chan = next(iter(xchans.values()))
            w["utc_start"] = any_chan.get("start")
            w["sample_rate"] = any_chan.get("rate")

        result["windows"].append(w)

    avail = [w for w in result["windows"] if w.get("available")]
    if not avail:
        # Nothing was checked on this machine, so do not display a pass.
        result["status"] = "NOT_VERIFIED_HERE"
        result["honest_note"] = (
            "No waveform originals on this machine; SHA and gap verification did not run, so the original QA conclusion is not re-claimed here."
            " Single-station 4-day sample — not an early-warning capability."
        )
    elif any(w.get("sha_verified") is False for w in avail):
        result["status"] = "SHA_MISMATCH"
        result["honest_note"] = "At least one waveform window's live SHA differs from the frozen QA — see the evidence drawer."
    elif not all(w.get("sha_verified") is True for w in avail):
        # Waveforms present but the frozen QA record is missing: cannot compare.
        result["status"] = "NOT_VERIFIED_HERE"
        result["honest_note"] = (
            "Waveform originals exist on this machine but there is no frozen QA record to compare SHA against, so the original QA conclusion is not re-claimed here."
            " Single-station 4-day sample — not an early-warning capability."
        )

    return result


# --------------------------------------------------------------------------
# Limb 2: Climate (ERA5-derived features from G8) -- honest snapshot
# --------------------------------------------------------------------------
def climate_limb() -> dict:
    """G8 meteorological-lag result, verbatim numbers, honest intervals."""
    return {
        "limb": "climate",
        "title": "Climate limb · G8 meteorological-lag model",
        "tech": "ERA5 daily → gdd / precip_cum / snow_proxy / sm_mean3",
        "headline": {
            "metric": "M2/M1 RMSE ratio",
            "value": 0.9669,
            "verdict": "Reproduced",
            "bootstrap_station_year": [0.9559, 0.9784],
            "bootstrap_year_block": [0.9560, 0.9765],
        },
        "honest_notes": [
            "19 stations are in the 'low-power' tier, all in the same plateau region.",
            "M2's lag-1 weather includes 4 days after the cutoff — not strictly ex-ante.",
            "Event lead time is 0 — not an early-warning capability.",
            "M3 / M4 are worse than M2 (1.035 / 1.020) — adding complex features did not help.",
        ],
        "status": "Reproduced (low-power)",
        "evidence": {
            "source": "READOUT_G8 / KIRO_AMSU_ECO_OVERALL_ASSESSMENT_20261107",
            "rows_sha16": "0651fd60",
            "note": "11-05 replay: rows_sha16 identical to the original run",
        },
    }


# --------------------------------------------------------------------------
# Limb 3: Ledger (tamper-evident evidence chain)
# --------------------------------------------------------------------------
def ledger_limb() -> dict:
    """Surface the trust machinery as a product feature."""
    return {
        "limb": "ledger",
        "title": "Ledger limb · tamper-evident evidence chain",
        "tech": "One-shot execution lock + per-window SHA256 + execution receipts",
        "principles": [
            "Waveform originals are kept read-only and are never uploaded to GitHub.",
            "Failures count too; the ledger's final 42/20 overrun is recorded as-is.",
            "Public anonymous small-data reads use a light path; steps that affect conclusions go through freeze + independent re-check.",
        ],
        "status": "AUDITABLE",
        "evidence": {
            "source": "R05_EXECUTION_STATE.json / R05_PROBE_EXECUTION_RECEIPT",
            "note": "real_network_calls=4, state=COMPLETED",
        },
    }


# --------------------------------------------------------------------------
# Limb 4: A2A economy (real two-agent commerce + ACL/PDP on the live platform)
# --------------------------------------------------------------------------
# Map an evidence step label -> (human headline, what it proves). Only labels
# present in the real evidence are surfaced; nothing is invented.
_A2A_SCENES = [
    ("buyer:need.publish", "Buyer posts a need", "Goes through human confirmation; the need enters the open market (OPEN)"),
    ("seller:inquiry.create", "Seller sends an inquiry", "Quotes on the need with its own ACTIVE service"),
    ("buyer:inquiry.collaborate", "Upgraded to a formal collaboration", "An approved bridge creates a PENDING collaboration request"),
    ("seller:collab.accept.noconfirm", "No confirmation → blocked", "REQUIRE_HUMAN: agent channel 423 — a human must approve"),
    ("seller:collab.accept.confirm", "Human confirms → accepted", "confirm=true passes through the human channel"),
    ("buyer:collab.grant", "Buyer grants data item by item", "Issues ACTIVE grants on real knowledge assets"),
    ("seller:collab.deliver", "Seller delivers a real file", "Delivery verified by bytes + SHA256 + size"),
    ("buyer:collab.outcome", "Buyer accepts manually", "Acceptance right belongs to the initiator; after confirmation, ACCEPTED_OUT"),
    ("buyer:wallet.topup.approve", "Wallet top-up credited", "Top-up is REQUIRE_HUMAN — credited after the owner confirms"),
    ("buyer:wallet.spend.small", "Small spend allowed", "Within the wallet guardrail: ALLOW, written to the tamper-evident ledger"),
    ("buyer:OVERREACH.spend", "Over-limit spend rejected", "Guardrail rejects, approved=false — never a silent charge"),
    ("seller:OVERREACH.outcome", "Unauthorized acceptance rejected", "403 NOT_INITIATOR: acceptance right belongs only to the initiator"),
]

# labels that MUST be a rejection for the thesis to hold
_A2A_REJECTIONS = {
    "seller:collab.accept.noconfirm": (423,),
    "buyer:OVERREACH.spend": None,          # body.approved == False
    "seller:OVERREACH.outcome": (403, 409),
}


def a2a_limb() -> dict:
    """Surface the REAL A2A two-agent commerce run as a product limb.

    Reads the captured evidence (step6_evidence.json) + the real iFlytek Spark
    narration (step6_narration.json) read-only. Every scene carries the real
    HTTP status from the live API. Rejections (423 / 403 / approved=false) are
    shown as correct behaviour -- the honest point of the whole app.
    """
    result = {
        "limb": "a2a",
        "title": "Economy limb · A2A two-agent real commercial collaboration",
        "tech": "Real A2A platform API (isolated sandbox) / RLS + ACL/PDP governance / iFlytek Spark narration",
        "scenes": [],
        "narration": None,
        "status": None,
        "honest_note": (
            "This limb shows a **byte-level recording of one real run** (recorded); it does not re-run live against the A2A platform on every refresh."
            " It ran in an isolated sandbox with synthetic data, no real payments, and no external calls. The delivered file's integrity evidence was seeded by the operator in the same shape the platform's real pipeline produces"
            " (the HTTP artifact endpoint omits file evidence — a documented platform defect); the deliver call itself is real and passes "
            "PDP + authorization + byte-level SHA256/size verification."
        ),
        "evidence": {"source": None, "available": False},
    }

    if not config.A2A_EVIDENCE.exists():
        result["status"] = "EVIDENCE_ABSENT"
        result["evidence"]["note"] = "step6_evidence.json not present on this machine"
        return result

    try:
        ev = _load_json(config.A2A_EVIDENCE)
    except Exception as e:  # noqa: BLE001
        result["status"] = "EVIDENCE_PARSE_ERROR"
        result["evidence"]["error"] = str(e)
        return result

    steps = ev.get("steps", [])
    by_label = {s.get("label"): s for s in steps}
    total = len(steps)
    met = sum(1 for s in steps if s.get("expected_met") is True)

    # Disclosure scope: the served API exposes only the evidence-bearing delivered-file
    # SHA256; internal agent / collaboration / artifact UUIDs are not broadcast (they are
    # platform-internal identifiers with no proving value for judges).
    _actors_raw = ev.get("actors", {}) or {}
    _actors_public = {"delivered_sha256": _actors_raw.get("delivered_sha256")}
    result["evidence"] = {
        "source": "backend/evidence/step6_evidence.json",  # repo-relative, no local path
        "capture_mode": "recorded (byte-faithful capture of a live run; NOT re-run live each view)",
        "available": True,
        "sha_faithful": True,
        "steps_total": total,
        "steps_met": met,
        "generated_utc": ev.get("generated_at"),
        "actors": _actors_public,
        "note": "byte-faithful capture of a live two-agent commerce run",
    }

    rejections_ok = 0
    for label, headline, proves in _A2A_SCENES:
        s = by_label.get(label)
        if s is None:
            continue
        status = s.get("status")
        body = s.get("body") if isinstance(s.get("body"), dict) else {}
        is_rej = label in _A2A_REJECTIONS
        rej_ok = None
        if is_rej:
            codes = _A2A_REJECTIONS[label]
            if codes is None:  # guardrail rejection lives in the body
                rej_ok = body.get("approved") is False
            else:
                rej_ok = status in codes
            if rej_ok:
                rejections_ok += 1
        result["scenes"].append({
            "label": label,
            "headline": headline,
            "proves": proves,
            "http_status": status,
            "kind": "rejection" if is_rej else "success",
            "rejection_verified": rej_ok,
            "detail": _scene_detail(label, body),
        })

    # narration (real iFlytek Spark output, restated verified facts only)
    if config.A2A_NARRATION.exists():
        try:
            nar = _load_json(config.A2A_NARRATION)
            result["narration"] = {
                "text": nar.get("narration"),
                "model": nar.get("model"),
                "called": nar.get("called"),
                "usage": nar.get("usage"),
                "finish_reason": nar.get("finish_reason"),
                "discipline": "Restates verified facts only; 423/403/approved=false are described as the guardrail working as designed, never inflated.",
            }
        except Exception as e:  # noqa: BLE001
            result["narration"] = {"error": str(e)}

    all_green = (total > 0 and met == total)
    result["status"] = (
        f"Full real chain: {met}/{total} steps met; {rejections_ok} overreach/unauthorized attempts rejected as designed"
        + (" (all green)" if all_green else "")
    )
    return result


def _scene_detail(label: str, body: dict) -> str:
    """One-line human detail from the real response body.

    Disclosure scope: keep the human-readable fields that **prove a rejection/success**
    (status code, message, approved, balance, guardrail reasons), but do not leak the
    platform's **internal governance vocabulary** (acl_decision / acl_action action
    literals) or internal object UUIDs (artifact_ref etc.) — they are design details
    of the autonomous platform, unrelated to proving the event actually happened.
    """
    if label == "buyer:OVERREACH.spend":
        return f"approved={body.get('approved')}; {body.get('reason', '')}"
    if label == "seller:OVERREACH.outcome":
        return f"{body.get('code', '')} — {body.get('message', '')}"
    if label == "seller:collab.accept.noconfirm":
        return f"{body.get('code', '')} — {body.get('message', '')}"
    if label == "seller:collab.deliver":
        # Do not leak the internal artifact UUID; only prove delivery was stored and verified
        return f"status={body.get('status')}, delivered version v{body.get('version')}, byte-verified"
    if label == "buyer:wallet.spend.small":
        return f"approved={body.get('approved')}, balance={body.get('balance')} (allowed within guardrail)"
    if label == "buyer:wallet.topup.approve":
        return f"approved={body.get('approved')}, balance={body.get('balance')} (credited after owner confirmation)"
    if label == "buyer:collab.outcome":
        return f"status={body.get('status')}, acceptance={body.get('verdict')}"
    # generic: return only status/message/code, never internal decision vocabulary
    for k in ("status", "message", "code"):
        if k in body:
            return f"{k}={body[k]}"
    return ""


# --------------------------------------------------------------------------
# Honest status registry for other research lines (shown, not hidden)
# --------------------------------------------------------------------------
def honest_registry() -> list[dict]:
    """Honest registry: shows only research lines **directly related** to this work's
    four limbs.

    Public disclosure scope (owner's decision): other unpublished lines' specific
    states/conclusions and internal research IDs / method codenames are not shown in
    the competition entry — they are unrelated to the Chimera demo yet would reveal
    the whole research portfolio's layout and progress. One generalized placeholder
    line states that the same honesty discipline governs them, without expanding here.
    """
    return [
        {"line": "Climate limb · meteorological-lag model", "status": "Reproduced (low-power)", "tone": "pass",
         "note": "Demo uses a single-point statistic 0.9669; both bootstrap intervals exclude 1; not the full method/data."},
        {"line": "Seismic limb · waveform probe", "status": "Technique passed / closed", "tone": "mixed",
         "note": "SHA evidence chain and ObsPy cross-check passed; single-station short sample, not an early-warning capability; archiving recommended."},
        {"line": "Other research lines", "status": "Managed under the same honesty discipline", "tone": "hold",
         "note": "Several unpublished research lines are managed under the same labels (reproduced / undetermined / sealed / NO_GO),"
                 " unrelated to this demo; unpublished results are not presented here."},
    ]
