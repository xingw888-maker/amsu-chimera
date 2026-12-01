# AMSU Chimera — Devpost Submission Notes

> Copy each section below into the corresponding Devpost field. All sections are in English for the international judges.

## Elevator pitch (one line, ≤200 characters)
A Frankenstein stitch of seismology, climate science, a tamper-evident ledger,
and a real two-agent economy — an honest system that dares to say "I don't know"
and dares to say "no" when an agent overreaches.

## Inspiration
Every AI demo brags "I can predict the future". We wanted to stitch the opposite: a system that combines seismic waveforms, climate reanalysis, satellite signals and a tamper-evident evidence chain — yet **dares to state its own uncertainty honestly**. The material comes from a real, running environmental-observation research system, whose most valuable discipline is "only say what the data supports".

## What it does
AMSU Chimera stitches mutually incompatible technologies into one pipeline:
- **Seismic limb**: ObsPy reads real miniSEED waveforms, computes SHA256 live and compares against the frozen QA, proving the evidence chain was never tampered with.
- **Climate limb**: shows the G8 meteorological-lag model's real result (M2/M1=0.9669, "Reproduced"), and **proactively declares** it low-power, not strictly ex-ante, and not an early warning.
- **Ledger limb**: turns the one-shot execution lock + per-window SHA tamper-evident mechanism into a visible product feature.
- **A2A economy limb**: a **real two-agent commercial collaboration** — buyer posts a need, seller takes the job, delivers a real file, buyer accepts — all over the real A2A platform API (isolated sandbox, synthetic data), 37/37 steps green. The real pitch is the three places where overreach is **rejected on the spot**: accepting without human confirmation → 423; an agent trying to overspend 990,000 → guardrail rejection, approved=false; accepting on the other party's behalf → 403. iFlytek Spark generates the narration, **restating verified facts only** — even the rejected steps are described honestly as "the guardrail working as designed".
- **Honest registry**: real statuses such as `NO_GO / Sealed / In progress / Low-power` are put on the table instead of hidden away.
Every signal has an "evidence drawer" beside it — open it to see SHAs, HTTP statuses, confidence intervals and real responses. Honesty is the feature.

## How we built it
A Python standard-library HTTP service + ObsPy for waveforms, and a vanilla single-page frontend. At the core is an orchestrator that schedules each data source as an independent read-only agent and stitches them into a single response. The entire stitching layer was built from scratch by Kiro during the submission period (see KIRO_WRITEUP.md).

**On what "real" means for the A2A limb (stated plainly, to avoid misunderstanding)**: the A2A economy limb shows a **byte-level recording of one real run** — we ran the full commercial chain against the real A2A platform API in an isolated sandbox and recorded every step's real response (including the three rejected overreach attempts) into `backend/evidence/`. The application displays that recording; it does **not** reconnect to the platform and re-run on every refresh. This keeps the demo self-contained and reproducible offline, dependent on no live service or key, while every number still comes from one real call. The delivered file's file-evidence was seeded by the operator in the same shape the real pipeline produces (the platform's HTTP artifact endpoint does not write file evidence — a documented defect), but the deliver call itself is real and passes PDP + authorization + byte-by-byte SHA256/size verification.

## New vs. existing (an honest split, per the "Only new projects" rule)
- **Built entirely new during the submission period**: the whole `hackathon-chimera` application — the backend stitching line, the four limbs, the frontend, the evidence drawer, the honest registry, the .kiro specs and guard hook; and the scripts that drive the real two-agent commercial collaboration + iFlytek narration (which produced the 37/37-green evidence in the isolated sandbox).
- **Pre-existing, used only as read-only data sources / runtime bases**: the R05 waveform originals, the R05 QA conclusions, the G8 model statistics; and the A2A platform itself (a pre-existing governance platform, deployed into an isolated sandbox as the A2A limb's runtime base). Chimera never modifies or uploads research originals; the A2A evidence is a read-only capture of real call results against the platform API.

## Challenges
The biggest tension was not technical — it was **resisting the temptation to package the conclusions more beautifully**. We wrote the rule into the steering files, and the numbers in the UI come verbatim from frozen records, displayed together with their original status labels (Reproduced, Undetermined, NO_GO); on a machine without the originals, the UI states plainly "not verified on this machine" instead of re-claiming a pass.

## Accomplishments
Two hard pieces of evidence, neither fabricated:
1. For the seismic limb's 4 waveform windows, the live SHA matches the frozen QA **one by one**, and the ObsPy cross-check finds zero gaps.
2. In the A2A economy limb, one real two-agent commercial collaboration ran **37/37 steps green**, and all three overreach attempts (no human confirmation / over-limit spend / unauthorized acceptance) were **rejected on the spot, as they happened**, by the platform's ACL/PDP (423 / approved=false / 403) — turning "governance guardrails" into a demonstrable selling point.

## What we learned
In an age of AI exaggeration, "auditable honesty" is itself the scarcest product feature — not just "daring to say I don't know", but the system **daring to say no on the spot** when asked to overreach, with even the LLM narration forbidden from dressing a rejection up as a success.

## What's next
Waveform visualization, connecting the A2A limb to the live online API (currently real captured evidence), and adding more modalities.

## Built with
python, obspy, miniseed, html, css, javascript, kiro, a2a-platform, postgresql, iflytek-spark

## Try it out
- GitHub: https://github.com/xingw888-maker/amsu-chimera
- Demo video: https://youtu.be/m7s0dw72fpk
- Run: `python -E backend/app.py` → http://127.0.0.1:8099
