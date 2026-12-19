# Repository relations
Repository: codex-loop-starter

## tas_autopilot
- Status: confirmed
- Relationship: TAS readiness consumer of this repository's published GOAL and MILESTONES documents.
- Responsibility: codex-loop-starter owns the repository purpose, plan, milestones, and worker instructions; tas_autopilot owns same-commit parsing of GOAL's Next Action, ready Work resolution, and dispatch gates.
- Canonical sources: codex-loop-starter: `ORDER.md`, `docs/GOAL.md`, `docs/MILESTONES.md`, `docs/DOT.md`; tas_autopilot: `tas_autopilot/control_plane/repo_intent.py`.
- Change rule: when `docs/GOAL.md` or `docs/MILESTONES.md` changes, run `published_goal_at` against the resulting commit and confirm the unique Next Action resolves to its ready Work; the parser is owned by `tas_autopilot/control_plane/repo_intent.py`.
- Evidence: codex-loop-starter:docs/GOAL.md sha256:2a92f208c02a8ee559046495821a75933db76c9b81915fc73e05620ef443c022
- Evidence: codex-loop-starter:docs/MILESTONES.md sha256:73d856c3c766d4a2f8414c2d75efcc728d1f4193c856439c04b726f6bdf9d0c9
- Evidence: codex-loop-starter:docs/DOT.md sha256:13f6b291dc7d4f734ba09fb6070543159888bc6c1d9d027a4e49e17418c4cdb9
- Evidence: tas_autopilot:tas_autopilot/control_plane/repo_intent.py sha256:ade0cd677cbd049872447b918f8eb2aa6945ffc2477a7acb6230018b60005ee8
- Observation: `published_goal_at` reads committed GOAL and MILESTONES at one exact revision; `_milestone_work` requires one active Next Action and a ready Work card with Task and Acceptance fields.
