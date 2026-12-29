# Long-term goal

[Short-term plan](../ORDER.md) · [Evaluation](../EVAL.md) · [Execution milestones](MILESTONES.md)

Plan ID: `CLSP-PLAN-001` — the same ID owned by [ORDER.md](../ORDER.md#plan-identity-and-scope). This file is the durable overall plan; short-term sequencing stays in ORDER.md, Work state and evidence in [MILESTONES.md](MILESTONES.md).

## Purpose and destination

Maintain a one-command Codex starter whose setup, bounded effects, test behavior, and result record are reproducibly verified ([PURPOSE.md](../PURPOSE.md)). The destination is a tested setup-to-result path for the sample job, with failure handling and user instructions matching observed filesystem effects. Jobs run sequentially.

## Long-term outcomes

| Outcome | Depends on | Evidence state |
| --- | --- | --- |
| O1 The real one-command success path is verified inside the `try-loop/` write boundary (`MS-001-W1`). | Local shell and Python with temporary-directory fixtures. | verified; see [MS-001 Evidence](MILESTONES.md#ms-001-evidence) |
| O2 Driver success, Codex failure, test failure, result records, default stop behavior, and prompt cleanup are verified with real subprocesses (`MS-002-W1`). | O1 | verified; see [MS-002 Evidence](MILESTONES.md#ms-002-evidence) |
| O3 Scoped README claims match source and verified behavior; real Codex and network behavior stay labeled unobserved (`MS-003-W1`). | O1, O2 | verified; see [MS-003 Evidence](MILESTONES.md#ms-003-evidence) |

## Revision criteria

Reassess this plan only when:

- the purpose or constraints in PURPOSE.md or ORDER.md change;
- a milestone passes or fails with revision-tied evidence;
- scoped evidence changes a plan assumption;
- a link or Work ID is invalidated.

A replan keeps the Plan ID and reuses completed Work IDs and their evidence; it does not replace them.

## Exit

All three outcomes have revision-tied evidence and the scoped README claims match verified behavior. Reaching the exit does not retire this file: keep it and the evidence that established it.
