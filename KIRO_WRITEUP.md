# How AMSU Chimera Was Built with Kiro

> The Kiroween rules require a write-up of "how Kiro was used", and insufficient Kiro usage can be grounds for disqualification.
> This document records Kiro's actual involvement in this project honestly — the entire stitching layer was built from scratch by Kiro.

## In one sentence
AMSU Chimera's code, specs, steering and hook configuration were all written inside Kiro, driven by Kiro, during the submission period. Kiro did not merely autocomplete code — it carried the architecture, implementation, verification and compliance checking.

## What Kiro actually did

### 1. Spec (.kiro/specs/chimera-stitch/)
Kiro wrote the requirements → design → tasks trio (with EARS-format acceptance criteria).
**Note: this spec was written after the first working versions of the backend and frontend**, to pin down the design, acceptance criteria and compliance requirements — it was not written before the implementation. The 4th limb (the A2A economy limb) was added later and is not part of this spec.

### 2. Steering (.kiro/steering/)
- `product.md`: records the red line — "conclusion wording may only be copied verbatim; honesty statuses must be displayed".
- `tech.md` / `structure.md`: record the tech stack, architecture conventions (every limb must carry an evidence block), and directory structure.
These files were also added after the first implementation. The development sessions' working directory was not this project's directory, so we have no evidence that Kiro auto-loaded them while writing every piece of code, and we make no such claim here.

### 3. Agent Hook (.kiro/hooks/readonly-guard.json)
We used Kiro to create a PreToolUse hook: before a write, it prompts to confirm the target is not inside the read-only research-originals paths.
**When Kiro created it, it explicitly warned that it "takes effect from the next session", and the development record contains no evidence that it ever triggered — so we do not claim it blocked any write.**
What actually guarantees "originals stay read-only" is the code itself: the loaders only ever open waveforms and JSONs read-only, and the backend contains no code that writes to those paths (verifiable directly in `backend/`).

### 4. Tool-driven implementation and verification
Kiro used its file tools to write the backend (app.py / limbs.py / config.py) and the frontend (single page), and its terminal tools to start the local service, call `/api/chimera`, confirm that all 4 waveform windows' live SHA matched the frozen QA **exactly**, and that all static assets returned 200. The verification was actually run, not merely claimed.

### 5. The 4th limb: a real two-agent commercial collaboration (Kiro's most intensive stretch)
The A2A economy limb is not a mock. Kiro did this real work:
- **Read the existing A2A platform source** (auth/agent/market/collab/wallet/missions routes + the PDP wiring table) and reconstructed the real commercial-collaboration contract from the source instead of guessing the API;
- **Wrote the driver script** (`s6_commerce.py`) and ran the full commercial chain against the real platform API inside an **isolated sandbox**: buyer posts a need → seller takes the job → delivers a real file → buyer accepts — and deliberately triggered three overreach attempts;
- **Ran it and captured the evidence**: 37/37 steps green; the three overreach attempts rejected on the spot by the platform's ACL/PDP (423 / approved=false / 403), with a **redacted public summary** of those outcomes in `backend/evidence/step6_evidence.json` (the original API response bodies are not distributed);
- **Connected iFlytek Spark** to generate the narration (`s6_narrate.py`), with the prompt locked to "restate verified facts only"; in testing it described the rejected steps honestly as "the guardrail working as designed", without inflation;
- **Wired the evidence into the frontend**: `a2a_limb()` in `limbs.py` reads the evidence and renders the 12 scenes + the evidence drawer + the iFlytek narration.
This stretch turned a real governance platform's "safe rejections" into a demonstrable product pitch.

### 6. Tool-driven verification (full stack)
Kiro ran and confirmed: all 4 limbs present, seismic 4/4 SHA ✓, A2A 37/37 green, all three rejections verified, iFlytek called=True. The verification was run, not claimed.

### 7. Compliance gatekeeping
Kiro proactively identified Kiroween's hard gates (a root-level `/.kiro`, it must not be gitignored, LICENSE, "Only new projects") and fixed them one by one — including adding an explicit comment in `.gitignore` warning not to exclude `.kiro`.

## New vs. existing (eligibility statement — per "Only new projects created after 2026-10-30")

**This repository (`hackathon-chimera`) is an integration application created entirely new during the contest**: local development began on 2026-11-08, and the repo's public commit history starts on 2026-11-09 (both after the 2026-10-30 threshold). Built new: the backend stitcher, the four limbs, the single-page frontend, the evidence drawer, the honest registry, the `.kiro` specs/steering/hook, and the scripts that drive the real two-agent commercial collaboration + iFlytek narration.

**Pre-existing results referenced as read-only data sources / runtime bases (not modified by this project, and their source is not included in this repo)**:
- R05 seismic waveform originals, R05 frozen QA, G8 meteorological-lag model statistics — read-only references, verified live, never rewritten or uploaded;
- The A2A governance platform — a pre-existing platform, deployed into an **isolated sandbox** as the A2A limb's runtime base. This repo does not contain the A2A platform source. Public `backend/evidence/` contains only **redacted test outcomes** and generated narration. It does not preserve raw API response bodies or confirmation tokens. The historic original capture is not part of the present main-branch file.

In other words: the integration application itself is new; the scientific conclusions and the governance platform it integrates are pre-existing, read-only, and disclosed as such.

## Why this shows Kiro's value
In this project Kiro did the architecture, implementation, verification and compliance checking, and it wrote the "never inflate a conclusion" red line into the steering and the spec — and into the interface itself: the numbers in the UI come verbatim from frozen records, the status labels (Reproduced, Undetermined, NO_GO) are displayed alongside them, and when no original exists, the UI states plainly "not verified on this machine" instead of re-claiming a pass. The tool did not do the science for us, but it helped us land "only say what the data supports" in the code and in the UI.
