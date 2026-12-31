# Change log

- 2026-12-29: MS-003-W1 completed. Scoped README claims mapped to sources and MS-001/MS-002 evidence in `docs/MILESTONES.md` (MS-003 Evidence); the only verified contradiction (curl missing from the prerequisite list) corrected in `README.md`; real Codex/network behavior remains labeled unverified. Plan `CLSP-PLAN-001` reached its exit; GOAL moved to the waiting shape validated by `tas_autopilot/control_plane/repo_intent.py` (`published_goal_from_files`, `milestone_issue=''`). Evidence: `sha256sum docs/MILESTONES.md docs/GOAL.md docs/DOT.md` recorded in [relations.md](relations.md).

## Nested unittest evidence isolation (2027-01-01)

The discovery fixture now uses the same child environment as the other real driver cases. With AI Hub on a2c5bdb, running the discovery case alone passed but made the parent report invalid (unittest_source_outside_worktree). With isolation, the saved MS-003-W1 selection yielded 8/8 matched passes and MS-001-W1 yielded 1/1. Production commands and source validation remain unchanged.

- Starter user — “Does discovery still execute the generated test?” The case checks that unittest runs one test and the nested assertion succeeds.
- Test maintainer — “A clean shell could hide inherited instrumentation.” The test injects an outer report setting and checks inside the generated test that it is absent.
- Evidence reviewer — “Could fixing the child hide parent failures?” Only the fixture subprocess receives the filtered environment. The ordinary runner still collects the eight parent cases.
