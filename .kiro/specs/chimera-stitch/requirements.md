# Requirements — Chimera Stitch

## Introduction
Stitch mutually incompatible technologies (seismic waveforms, climate reanalysis, a tamper-evident ledger) into one chimera web application, and make it a demonstrable Kiroween Frankenstein-track entry while holding the research-honesty red line.

## Requirements

### Requirement 1: Load real research artifacts read-only
**User story:** As a judge, I want to see real data driving the demo, not hard-coded fake data.
#### Acceptance criteria
1. WHEN the service starts THEN the system SHALL load the R05 waveforms and QA conclusions from read-only paths.
2. WHEN a waveform file exists THEN the system SHALL compute its SHA256 live and compare it against the frozen QA's sha256.
3. IF any original path is missing THEN the system SHALL degrade to a snapshot and label it in the UI, rather than crash or fabricate.
4. The system SHALL NEVER write back to or modify any original.

### Requirement 2: The chimera stitching line
**User story:** As a contestant, I want to schedule heterogeneous data sources as independent agents and stitch them into one response.
#### Acceptance criteria
1. Each limb SHALL return a structure containing `evidence` (source/sha/status).
2. The orchestrator SHALL stitch all limbs into a single `/api/chimera` response.
3. The narrator SHALL restate verified facts only, and SHALL NOT upgrade any verdict.

### Requirement 3: Honesty as a feature
**User story:** As a judge, I want to see the system's uncertainty and red lines at a glance.
#### Acceptance criteria
1. The UI SHALL provide an "evidence drawer" for each limb, showing SHA / intervals / status.
2. The UI SHALL display the "honest registry", containing original statuses such as `Reproduced / Undetermined / NO_GO / Sealed / In progress`.
3. No conclusion SHALL be presented in wording that goes beyond the original source's own wording.

### Requirement 4: Runnable and compliant
#### Acceptance criteria
1. The system SHALL start locally with `python -E app.py`, bound only to 127.0.0.1.
2. The repo root SHALL contain the `/.kiro` directory, and it SHALL NOT be excluded by `.gitignore`.
3. The repo SHALL contain a LICENSE and run instructions.
