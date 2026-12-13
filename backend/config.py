"""Configuration for AMSU Chimera.

All paths point to EXISTING, READ-ONLY research artifacts.
Nothing here is ever written back. If a path is missing, the loader
falls back gracefully and the UI says so -- the demo still runs.

Local-machine paths are NOT hardcoded. They are read from environment
variables so the public repo exposes no personal directory layout:

    AMSU_R05_PROBE_DIR   -> directory holding P1..P4 .mseed waveforms
    AMSU_R05_QA_TIMING   -> path to the frozen R05_PROBE_QA_TIMING_V4.json

If unset, they default to repo-relative `backend/local_data/...`, which
is .gitignore'd. Judges can run the app with these unset: the seismic limb
degrades honestly ("waveform not present") while the other three limbs --
including the self-contained A2A economy limb -- run fully from bundled
evidence.
"""
import os
from pathlib import Path

_LOCAL = Path(__file__).parent / "local_data"   # repo-relative, gitignored

# --- Real research artifacts (read-only; paths via env, never hardcoded) ---
R05_PROBE_DIR = Path(os.environ.get("AMSU_R05_PROBE_DIR", _LOCAL / "r05_probe"))
R05_WAVEFORMS = {
    "P1": R05_PROBE_DIR / "P1.mseed",
    "P2": R05_PROBE_DIR / "P2.mseed",
    "P3": R05_PROBE_DIR / "P3.mseed",
    "P4": R05_PROBE_DIR / "P4.mseed",
}
R05_QA_TIMING_V4 = Path(
    os.environ.get("AMSU_R05_QA_TIMING", _LOCAL / "R05_PROBE_QA_TIMING_V4.json")
)

# --- A2A economy limb: redacted public summary of an isolated sandbox run ---
# These are the byte-faithful results of a REAL two-agent commerce run against
# the live A2A platform API in an isolated sandbox (synthetic data, no real
# money, no external calls). The limb reads them read-only, same as every other
# limb. If absent, the limb degrades gracefully and says so.
A2A_EVIDENCE = Path(__file__).parent / "evidence" / "step6_evidence.json"
A2A_NARRATION = Path(__file__).parent / "evidence" / "step6_narration.json"

# --- Server ----------------------------------------------------------------
HOST = "127.0.0.1"
PORT = 8099

# --- Snapshot (used only when a real artifact is unavailable) -------------
# These mirror the real QA_TIMING_V4 numbers so the demo degrades gracefully
# without ever inventing data. They are clearly labelled as snapshot in the UI.
SNAPSHOT_DIR = Path(__file__).parent / "snapshot"
