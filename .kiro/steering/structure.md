# Structure Steering — AMSU Chimera

```
hackathon-chimera/
├── .kiro/                  # Kiro steering + spec + hooks (required for the submission; must not be gitignored)
│   ├── steering/           # product / tech / structure guidance
│   ├── specs/              # chimera-stitch spec (requirements/design/tasks)
│   └── hooks/              # read-only guard hook
├── LICENSE                 # MIT
├── README.md               # run instructions + safety boundaries
├── requirements.txt        # obspy
├── backend/
│   ├── app.py              # http service + orchestrator (the stitching line)
│   ├── config.py           # read-only data paths
│   └── limbs.py            # seismic / climate / ledger limbs + honest registry
└── frontend/
    ├── index.html          # signal cards + honest registry + evidence drawer
    ├── style.css
    └── app.js
```

## Naming and placement
- New limbs go in `backend/limbs.py`, with function names of the form `<name>_limb()`.
- Frontend rendering logic is centralized in `frontend/app.js`.
- Paths to pre-existing research data sources are written only in `backend/config.py`, never scattered around.
