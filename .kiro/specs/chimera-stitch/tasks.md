# Tasks — Chimera Stitch

> Note: this spec was written after the first working versions of the backend and frontend, to pin down the design and acceptance criteria.
> The 4th limb (the A2A economy limb, which reads the real call records in `backend/evidence/`) was added later and is not part of this spec.

- [x] 1. Backend skeleton (config / read-only paths)
  - Create config.py, centralizing all read-only data paths
  - _Requirements: 1.1, 4.1_

- [x] 2. Seismic limb + SHA evidence chain
  - ObsPy reads waveforms, live SHA compared against frozen QA, coverage / zero-gap figures
  - _Requirements: 1.1, 1.2, 1.4, 2.1_

- [x] 3. Climate limb + ledger limb + honest registry
  - Numbers copied verbatim, honest notes, status registry across all lines
  - _Requirements: 2.1, 3.2, 3.3_

- [x] 4. Orchestrator stitching line + narrator
  - build_chimera stitches all limbs; the narration restates without upgrading
  - _Requirements: 2.2, 2.3_

- [x] 5. Frontend: signal cards + evidence drawer + honest registry
  - fetch /api/chimera and render; the drawer shows SHA / intervals / status
  - _Requirements: 3.1, 3.2_

- [x] 6. Service and static files (with path-traversal protection, bound only to 127.0.0.1)
  - _Requirements: 4.1_

- [x] 7. End-to-end verification (all 4 real windows' SHA match, static files 200)
  - _Requirements: 1.1, 1.2_

- [x] 8. Compliance: .kiro directory / LICENSE / README / .gitignore does not exclude .kiro
  - _Requirements: 4.2, 4.3_

- [ ] 9. (Optional enhancement) Waveform visualization: draw a real BHZ segment inside the drawer
  - _Requirements: 3.1_

- [ ] 10. (Optional enhancement) Local LLM limb: connect ollama to translate multi-source results into plain language
  - _Requirements: 2.2_
