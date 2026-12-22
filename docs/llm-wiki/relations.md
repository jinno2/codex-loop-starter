# Repository relations
Repository: codex-loop-starter

## tas_autopilot
- Status: confirmed
- Relationship: TAS readiness consumer of this repository's published GOAL and MILESTONES documents.
- Responsibility: codex-loop-starter owns the repository purpose, plan, milestones, and worker instructions; tas_autopilot owns same-commit parsing of GOAL's Next Action, ready Work resolution, and dispatch gates.
- Canonical sources: codex-loop-starter: `ORDER.md`, `docs/GOAL.md`, `docs/MILESTONES.md`, `docs/DOT.md`; tas_autopilot: `tas_autopilot/control_plane/repo_intent.py`.
- Change rule: when `docs/GOAL.md` or `docs/MILESTONES.md` changes, run `published_goal_at` against the resulting commit and confirm the unique Next Action resolves to its ready Work; the parser is owned by `tas_autopilot/control_plane/repo_intent.py`.
- Evidence: codex-loop-starter:docs/GOAL.md sha256:2ace3c1de6cc046d04163d565810a5f717c9b8f90e9f9a4e9538a7acb7c4c684
- Evidence: codex-loop-starter:docs/MILESTONES.md sha256:5a3a13a73d5e7b893aa9840f3361cfadffa35affafc547639e5550d65e8d6a4b
- Evidence: codex-loop-starter:docs/DOT.md sha256:b5a2d0b927f92602ad05e3303d9d52e44de5e7eeafa4f10773b129349984356d
- Evidence: tas_autopilot:tas_autopilot/control_plane/repo_intent.py sha256:ade0cd677cbd049872447b918f8eb2aa6945ffc2477a7acb6230018b60005ee8
- Observation: `published_goal_at` reads committed GOAL and MILESTONES at one exact revision; `_milestone_work` requires one active Next Action and a ready Work card with Task and Acceptance fields.
