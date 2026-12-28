# Repository relations
Repository: codex-loop-starter

## tas_autopilot
- Status: confirmed
- Relationship: TAS readiness consumer of this repository's published GOAL and MILESTONES documents.
- Responsibility: codex-loop-starter owns the repository purpose, plan, milestones, and worker instructions; tas_autopilot owns same-commit parsing of GOAL's Next Action, ready Work resolution, and dispatch gates.
- Canonical sources: codex-loop-starter: `ORDER.md`, `docs/GOAL.md`, `docs/MILESTONES.md`, `docs/DOT.md`; tas_autopilot: `tas_autopilot/control_plane/repo_intent.py`.
- Change rule: when `docs/GOAL.md` or `docs/MILESTONES.md` changes, run `published_goal_at` against the resulting commit and confirm the unique Next Action resolves to its ready Work; the parser is owned by `tas_autopilot/control_plane/repo_intent.py`.
- Evidence: codex-loop-starter:docs/GOAL.md sha256:d2752d37c82eec0d6f1a230c7ad4853d3dc45acb5a1e7e1bf24a642d856b7d2b
- Evidence: codex-loop-starter:docs/MILESTONES.md sha256:e37cd62623aa7ceabf17779d621a509e911d2c8e63d5db5412cee29c9eb6da62
- Evidence: codex-loop-starter:docs/DOT.md sha256:6eb18d1d08d5362546316e5bdc6fdc9fc0ec57c73f3f9cbcffc488de1a63e67f
- Evidence: tas_autopilot:tas_autopilot/control_plane/repo_intent.py sha256:6d6e7119cbe0b1d8946f17c8708e4ebb921d95a835f648f3ab4f0a4e2f89f75d
- Observation: `published_goal_at` reads committed GOAL and MILESTONES at one exact revision; `_milestone_work` requires one active Next Action and a ready Work card with Task and Acceptance fields.
- Observation: After MS-001-W1 completed, `published_goal_at` on the resulting commit resolved the unique Next Action to ready Work `MS-002-W1` with no milestone issue; the tas_autopilot checksum was recomputed from the local checkout at its HEAD blob.
