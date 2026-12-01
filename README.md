# AMSU Chimera — A Trustworthy Multi-Signal Earth-Observation Chimera

> A Frankenstein-track entry: seismic waveforms, climate reanalysis, satellite vegetation, multi-agent orchestration, a local LLM and a tamper-evident evidence chain, stitched into one chimera application.
> **Design red line: we stitch technical pipelines only — we never inflate any research conclusion.** Every number carries its original wording, a SHA check, and an honest confidence interval / status label.

## What it is

A pipeline that stitches mutually incompatible technologies together:

| Limb | Technology | Real source | Status |
|---|---|---|---|
| Seismic limb | ObsPy / miniSEED parsing + SHA256 verification | R05 probe P1–P4 waveforms | ✅ Real |
| Climate limb | ERA5 daily derived features | G8 meteorological-lag model | ✅ Real |
| Ledger limb | One-shot lock + per-window SHA evidence chain | R05 control directory | ✅ Real |
| **A2A economy limb** | Real two-agent commercial collaboration + RLS/ACL/PDP governance + iFlytek Spark narration | The real A2A platform running in an isolated sandbox | ✅ Real (37/37 steps green) |

> The orchestrator schedules each data source as an independent, read-only agent, then stitches them into a single response.

## The core pitch: it dares to say "I don't know yet", and to say "no" on the spot

In a contest full of AI bragging, this chimera turns **honesty into a feature**, on two levels:

1. **It dares to say "I don't know"** — every signal has an "evidence drawer" showing SHAs, confidence intervals, and the system's own status labels: `Reproduced` / `Undetermined` / `NO_GO` / `Sealed`. Even with a positive result, the climate limb proactively declares itself "low-power, not strictly ex-ante, not an early warning".

2. **It dares to say "no" on the spot** — the A2A economy limb is a **real two-agent commercial collaboration** (buyer posts a need → seller takes the job → delivers a real file → buyer accepts; the whole chain runs over the real platform API, 37/37 steps green). The real pitch is the three places where overreach is **rejected on the spot**:
   - Seller accepts a job without human confirmation → **423** — a human must approve (REQUIRE_HUMAN);
   - An agent tries to spend 990,000 over the limit → the guardrail rejects it, **approved=false**, and not a cent moves;
   - Seller tries to accept the delivery on the buyer's behalf → **403 NOT_INITIATOR** — the acceptance right belongs only to the initiator.

   iFlytek Spark generates the narration, **restating verified facts only**: it describes the rejected steps honestly as "the guardrail working as designed", and never inflates the demo into "live in production / absolutely safe".

## Run

```bash
pip install -r requirements.txt   # skip if obspy is already installed
python backend/app.py             # start the local service at http://127.0.0.1:8099
```

Then open http://127.0.0.1:8099 in a browser.

## Judges' test guide

> The application is fully self-contained: the A2A limb reads the real evidence bundled with the repo (`backend/evidence/`), so it runs completely **with no external service and no keys**.

1. `python backend/app.py` → open http://127.0.0.1:8099 .
2. The top banner should say the chimera "stitches **4 heterogeneous limbs**".
3. **Seismic limb** → click "Evidence drawer": for each waveform window, the `live` and `frozen` SHA256 rows should match one by one (labeled "SHA match"), and the ObsPy gap count should be 0.
   - If no waveform originals exist on the machine, it degrades gracefully and honestly labels them "missing" — it never fabricates.
4. **A2A economy limb** → click "Evidence drawer": see the HTTP statuses of the 12 real steps, focusing on the three **rejections by design**:
   - `423` accepting without human confirmation (REQUIRE_HUMAN);
   - `approved=false` over-limit spend rejected by the guardrail (990,000);
   - `403 NOT_INITIATOR` accepting on the other party's behalf.
   - At the bottom is iFlytek Spark's real narration (with token usage), restating verified facts only.
5. **Honest registry**: see the real statuses the system surfaces on its own (e.g. "Reproduced (low-power)", "Technique passed / closed"), plus the generalized placeholder for other unpublished research lines — the system exposes its own uncertainty and boundaries instead of hiding them.

Headless self-check (optional): after starting the service, run the self-check snippet at the end of `DEMO_SCRIPT.md`; you should see
"4 limbs, A2A 37/37 all green, all three rejections verified, iFlytek called=True".

## Demo video

- YouTube: https://youtu.be/m7s0dw72fpk

## Where the A2A economy limb's evidence comes from

The A2A limb reads two **byte-level real captures** of evidence (`backend/evidence/`):
- `step6_evidence.json` — the 37 API steps of one real two-agent commercial collaboration (including the real response bodies of the three rejected overreach attempts);
- `step6_narration.json` — iFlytek Spark's real narration of that evidence (with token usage).

These were run against the real A2A platform API inside an **isolated sandbox**: synthetic data, no real payments, no external calls.
The delivered file's file-evidence was seeded by the operator in the same shape the real pipeline produces (the platform's HTTP artifact endpoint does not write file evidence — a documented defect), but the deliver call itself is real and passes PDP + authorization + byte-by-byte SHA256/size verification. This is disclosed as-is in the UI's "Honest note".

## Safety boundaries (strictly observed)

- Waveform originals are **read-only** — never written back, never uploaded.
- Numbers in the research-conclusion JSONs are **copied verbatim** — the wording is never altered.
- A2A evidence is a read-only capture; isolated sandbox, synthetic data, no real payments, no external calls. The iFlytek API key is passed only via environment variable — **never stored, never committed to the repo**.
- No production servers are touched, no controlled lock files are touched, no private keys are copied.
- All data loading paths are configurable in `backend/config.py`; when a file is missing, the demo degrades gracefully, labels it honestly, and still runs.

## Data sources & attribution

This work does not distribute any third-party raw data in the repo; it only reads/verifies existing local copies, or displays single-point statistics and hashes derived from them. Copyright and citation requirements for the public datasets belong to their respective sources:

- **Seismic waveforms**: USArray / Transportable Array (TA network), obtained via the IRIS / EarthScope data center.
  This work only computes and displays the SHA256 and metadata of waveform files; it **does not distribute waveform originals**.
  Acknowledgement: Data from the EarthScope/IRIS DMC (USArray Transportable Array).
- **Climate reanalysis**: daily features derived from ERA5 (Copernicus Climate Change Service / ECMWF).
  This work only displays one aggregate statistic derived from it; it **does not distribute ERA5 data**.
  Acknowledgement: Contains modified Copernicus Climate Change Service information (ERA5).
- **LLM narration**: iFlytek Spark, used only to restate verified facts; API credentials are never committed.

> If you reuse the data above, please follow each provider's license and citation requirements.

## Disclaimer

This work is a **technical demo for the Kiroween 2026 hackathon**, showing the idea of "stitching heterogeneous signals + auditable honesty". It is **not** a production-ready system:

- The seismic limb is a **single-station, short-sample probe**; it **is not an earthquake early-warning capability** and must not be used for disaster decisions.
- The climate limb is **low-power, not strictly ex-ante** retrospective statistics; it is **not a forecast or warning** and is not meteorological or investment advice.
- The A2A economy limb is a **synthetic-data demo inside an isolated sandbox**; it **involves no real money, real transactions, or real users**.
- This work provides no professional advice in medicine, law, finance, or safety.

The code is open-sourced under the MIT License (see `LICENSE`); rights in third-party data and models belong to their respective owners.
