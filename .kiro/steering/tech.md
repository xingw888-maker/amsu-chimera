# Tech Steering — AMSU Chimera

## Stack
- Backend: Python 3.14 standard library `http.server` (zero web-framework dependencies); the only external dependency is ObsPy (reads miniSEED).
- Frontend: vanilla HTML/CSS/JS single page, no build step.
- Run: `python -E app.py` → http://127.0.0.1:8099

## Architecture: the chimera's stitching line
- `backend/limbs.py`: each "limb" is an independent read-only data source, returning a dict carrying `evidence` (sha / source / status).
- `build_chimera()` in `backend/app.py` is the orchestrator: it calls the limbs the way one would schedule independent agents, and stitches them into one response.
- `backend/config.py`: centralizes all read-only data paths; when a file is missing, it degrades to a snapshot and the demo still runs.

## Conventions
- Any new limb must return an `evidence` block, or it may not enter the UI.
- No operation may write to an original's path.
- SHA verification: the live SHA is computed in real time and compared against the frozen QA's sha256; the result is displayed as-is (✓/✗/—).
- Windows environment: commands use PowerShell syntax; long-running services run as background processes and do not block.
