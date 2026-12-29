# Repository relations
Repository: codex-loop-starter

## tas_autopilot
- Status: confirmed
- Relationship: TAS readiness consumer of this repository's published GOAL and MILESTONES documents.
- Responsibility: codex-loop-starter owns the repository purpose, plan, milestones, and worker instructions; tas_autopilot owns same-commit parsing of GOAL's Next Action, ready Work resolution, and dispatch gates.
- Canonical sources: codex-loop-starter: `ORDER.md`, `docs/GOAL.md`, `docs/MILESTONES.md`, `docs/DOT.md`; tas_autopilot: `tas_autopilot/control_plane/repo_intent.py`.
- Change rule: when `docs/GOAL.md` or `docs/MILESTONES.md` changes, run `published_goal_at` against the resulting commit and confirm the unique Next Action resolves to its ready Work; the parser is owned by `tas_autopilot/control_plane/repo_intent.py`.
- Evidence: codex-loop-starter:docs/GOAL.md sha256:155d59ff4881e4770859ee6360b5363ca671a90f589bdeace7d97c25b67ac005
- Evidence: codex-loop-starter:docs/MILESTONES.md sha256:08f731ccc557ad4241aa101e6aab0d153cf41be453a30aca9b2439c4c13f2027
- Evidence: codex-loop-starter:docs/DOT.md sha256:a82e5542243bf62673f113e0dc6ab127b6c6c7b4a67f187882807206476faed1
- Evidence: tas_autopilot:tas_autopilot/control_plane/repo_intent.py sha256:6d6e7119cbe0b1d8946f17c8708e4ebb921d95a835f648f3ab4f0a4e2f89f75d
- Observation: `published_goal_at` reads committed GOAL and MILESTONES at one exact revision; `_milestone_work` requires one active Next Action and a ready Work card with Task and Acceptance fields.
- Observation: After MS-002-W1 completed, `published_goal_at` on the resulting commit `508fbc3c04bc8aaf232cbb0d9354d09d91a523d0` resolved the unique Next Action to ready Work `MS-003-W1` with no milestone issue; the tas_autopilot checksum was recomputed from the local checkout at its HEAD blob.
- Observation: After MS-003-W1 completed, GOAL publishes `Active Goal: none` with `## Next Action: none`; the parser's waiting discipline required `REPO_METADATA.json` `short_term.status=blocked` with `source` `ORDER.md` and a matching git-blob `source_hash`, and the corrected snapshot resolved `milestone_issue=''` with no ready Work via `published_goal_from_files` before publication.
- Observation: On the published commit `c4704280c730480a366eca90ae8955e17b87e226`, `published_goal_at` resolved the waiting goal (`source` `ORDER.md`, recorded blob equals current blob) with no milestone issue and no ready Work; an initial draft with `source` `docs/ORDER.md` failed with "待機根拠の short_term.source を公開版の通常ファイルとして確認できません", so the wait-basis path must be tree-relative to the repository root.
