# Repository relations
Repository: codex-loop-starter

## tas_autopilot
- Status: confirmed
- Relationship: TAS readiness consumer of this repository's published GOAL and MILESTONES documents.
- Responsibility: codex-loop-starter owns the repository purpose, plan, milestones, and worker instructions; tas_autopilot owns same-commit parsing of GOAL's Next Action, ready Work resolution, and dispatch gates.
- Canonical sources: codex-loop-starter: `ORDER.md`, `docs/GOAL.md`, `docs/MILESTONES.md`, `docs/DOT.md`; tas_autopilot: `tas_autopilot/control_plane/repo_intent.py`.
- Change rule: when `docs/GOAL.md` or `docs/MILESTONES.md` changes, run `published_goal_at` against the resulting commit and confirm the unique Next Action resolves to its ready Work; the parser is owned by `tas_autopilot/control_plane/repo_intent.py`.
- Evidence: codex-loop-starter:docs/GOAL.md sha256:41d58f4c1411ff33f79aede819aa878948e871fc0c5a744b0aada2a3188a0118
- Evidence: codex-loop-starter:docs/MILESTONES.md sha256:3ad1376757b4a56a565552b0bd5ecd606a27c745b822958ab146131807dc9b0d
- Evidence: codex-loop-starter:docs/DOT.md sha256:1ee4b7b238f7d435154ddee4e576d64489bbf2d950a145bde642ed3b0c5f1a77
- Evidence: tas_autopilot:tas_autopilot/control_plane/repo_intent.py sha256:6d6e7119cbe0b1d8946f17c8708e4ebb921d95a835f648f3ab4f0a4e2f89f75d
- Observation: `published_goal_at` reads committed GOAL and MILESTONES at one exact revision; `_milestone_work` requires one active Next Action and a ready Work card with Task and Acceptance fields.
- Observation: After MS-002-W1 completed, `published_goal_at` on the resulting commit `508fbc3c04bc8aaf232cbb0d9354d09d91a523d0` resolved the unique Next Action to ready Work `MS-003-W1` with no milestone issue; the tas_autopilot checksum was recomputed from the local checkout at its HEAD blob.
- Observation: After the MS-002-W1 recovery landed, `published_goal_at` on the final commit resolved the unique Next Action to ready Work `MS-003-W1` with no milestone issue; the tas_autopilot checksum was recomputed from the local checkout at its HEAD blob.
