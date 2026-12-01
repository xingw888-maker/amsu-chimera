# Design — Chimera Stitch

## Overview
A single-process local application. A Python stdlib HTTP service serves both the static frontend and `/api/chimera`. The backend stitches several "limbs" (independent read-only data sources) through an orchestrator into one response, and the frontend renders it as signal cards + evidence drawers + an honest registry.

## Components
### limbs.py (the limb layer)
- `seismic_limb()`: ObsPy reads the R05 waveforms, compares live SHA against the frozen QA, and takes coverage / zero-gap figures.
- `climate_limb()`: the G8 meteorological-lag results — numbers copied verbatim + honest notes.
- `ledger_limb()`: the tamper-evident evidence-chain principles.
- `honest_registry()`: the registry of real statuses across all lines.
- Contract: every returned dict must contain `evidence`.

### app.py (stitching line + service)
- `build_chimera()`: schedules the limbs → narrator (restates only) → stitches.
- `Handler`: `/api/chimera` returns JSON; all other paths serve frontend static files safely (path-traversal protection: after resolution, the path must be inside the frontend directory).

### frontend (presentation layer)
- `index.html / style.css / app.js`: fetch `/api/chimera` → render cards / drawers / registry.

## Data flow
Originals (read-only) → limbs (attach evidence) → orchestrator (stitch) → JSON → frontend rendering.

## Safety / compliance design
- Bound only to 127.0.0.1.
- Path-traversal protection for static files.
- Zero writes to originals; when a file is missing, degrade to a snapshot and label it.
- `.kiro` is not gitignored.

## Error handling
- API exception → 500 + JSON error; the frontend displays the error instead of staying silent.
- Waveform missing → that window is `available:false`; everything else works as usual.
