# AMSU Chimera — Devpost submission (English)

> Copy each section into the matching Devpost field. This is the English version
> of SUBMISSION.md, aligned with the public repo (no internal research codes).

## Elevator pitch (≤200 chars)
A Frankenstein stitch of seismology, climate science, a tamper-evident ledger, and a real two-agent economy — an honest system that dares to say "I don't know" and says "no" when an agent overreaches.

## Inspiration
Every AI demo claims it can "predict the future." We wanted to stitch the
opposite: a system that fuses seismic waveforms, climate reanalysis, and a
tamper-evident evidence chain — yet honestly states what it does not know. The
raw material comes from a real environmental-observation research system whose
most valuable discipline is "only claim what the data supports."

## What it does
AMSU Chimera stitches incompatible technologies into one pipeline, and every
signal has an "evidence drawer" you can open to see the proof:

- **Seismic limb** — ObsPy reads real miniSEED waveforms, computes SHA256 live,
  and compares against a frozen QA record to prove the evidence chain was not
  tampered with (ObsPy cross-check: zero gaps).
- **Climate limb** — shows a real meteorological-lag result (an RMSE ratio of
  0.9669, "reproduced") and *proactively declares* it is low-power,
  not-strictly-ex-ante, and NOT an early-warning capability.
- **Ledger limb** — turns a one-shot execution lock + per-window SHA chain into
  a visible, tamper-evident product feature.
- **A2A economy limb** — a **real two-agent commercial collaboration**: a buyer
  posts a need, a seller quotes and accepts, delivers a real file, and the buyer
  signs off — all through a real A2A platform API (isolated sandbox, synthetic
  data), 37 steps all green. The real highlight is three **deliberate overreach
  attempts that were rejected on the spot**: accepting an order without human
  confirmation → 423 (REQUIRE_HUMAN); an agent trying to spend 990,000 → blocked
  by the wallet guardrail (approved=false); a party trying to sign off a job that
  isn't theirs → 403 NOT_INITIATOR. An iFlytek Spark LLM narrates the run and is
  constrained to restate verified facts only — it even describes the rejections
  as "the guardrail working as designed," never inflating the result.
- **Honest registry** — surfaces the system's real limitations and boundaries
  instead of hiding them.

## How we built it
A Python standard-library HTTP server + ObsPy for waveforms; a vanilla
single-page frontend. The core is an orchestrator that calls each data source as
an independent, read-only agent and stitches them into a single response. The
entire stitching layer was built from scratch inside Kiro during the submission
window (see KIRO_WRITEUP.md).

**On what "real" means for the A2A limb (stated plainly to avoid confusion):**
the A2A limb shows a **byte-faithful recording of a real run** — we drove the
full commercial chain against a real A2A platform API in an isolated sandbox and
recorded every real response (including the three rejections) into
`backend/evidence/`. The app displays that recording; it does **not** re-run the
platform live on every page load. This keeps the demo self-contained and
reproducible offline, with no external service or key required, while every
number still comes from a real call. The delivered file's integrity evidence was
seeded by the operator in the same shape the platform's real pipeline produces
(the HTTP artifact endpoint omits file evidence — a documented platform defect),
but the deliver call itself is real and passes PDP + authorization + byte-level
SHA256/size verification.

## New vs. existing (honest separation — complies with "Only new projects")
- **Built entirely during the submission window:** the whole `hackathon-chimera`
  app — backend stitching layer, four limbs, frontend, evidence drawer, honest
  registry, the `.kiro` specs/steering/guard-hook, and the scripts that drove the
  real two-agent collaboration + LLM narration (producing the 37-step all-green
  evidence in the isolated sandbox).
- **Pre-existing, used read-only as data sources / substrate:** the raw research
  artifacts (waveforms, frozen QA, a derived model statistic); and the A2A
  platform itself (a pre-existing governance platform deployed to an isolated
  sandbox as the limb's runtime). Chimera never modifies or uploads the research
  originals; the A2A evidence is a read-only capture of real API-call results.
  The public repo contains no production source, secrets, or internal data.

## Challenges
The hardest tension wasn't technical — it was **resisting the temptation to make
the conclusions look prettier than the data supports.** We wrote the rule into a
steering file and kept the UI numbers as verbatim copies of the frozen records,
shown with their original status labels ("reproduced", "inconclusive", "NO_GO").
On a machine without the waveform originals, the seismic card says "not verified
here" instead of repeating a pass.

## Accomplishments
Two pieces of hard, non-fabricated evidence:
1. In the seismic limb, the live SHA of each of 4 waveform windows matches the
   frozen QA **exactly**, with zero ObsPy cross-check gaps.
2. The A2A economy limb ran a real two-agent collaboration **37 steps all green**,
   and three overreach attempts (no human confirmation / over-limit spend /
   signing off someone else's job) were **rejected on the spot** by the platform's
   ACL/PDP (423 / approved=false / 403) — turning "governance guardrails" into a
   demonstrable feature.

## What we learned
In an era of AI hype, **auditable honesty** is the scarcest product feature — not
only daring to say "I don't know," but having the system say "no" when asked to
overreach, and refusing to let even the LLM narration dress a rejection up as a
success.

## What's next
Waveform visualization; wiring the A2A limb to a live online API (currently a
faithful recording); adding more modalities.

## Built with
python, obspy, miniseed, html, css, javascript, kiro, a2a-platform, postgresql, iflytek-spark

## Try it out
- GitHub: https://github.com/xingw888-maker/amsu-chimera
- Demo video: https://youtu.be/m7s0dw72fpk
- Run: `python -E backend/app.py` → http://127.0.0.1:8099
- Self-contained: no external services or API keys required.

## Disclaimer (for the submission page too)
This is a hackathon technology demo, not a production system. The seismic limb is
a single-station short-sample probe and is NOT earthquake early-warning. The
climate limb is a low-power, retrospective statistic, not a forecast. The A2A
limb is an isolated synthetic-data demo with no real money, trades, or users.
Code is MIT-licensed; third-party data/models belong to their respective owners
(seismic data: EarthScope/IRIS DMC, USArray Transportable Array; climate:
Copernicus/ERA5).
