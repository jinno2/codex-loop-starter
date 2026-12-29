# Short-term plan

[Durable plan](docs/GOAL_LONG_TERM.md) · [Evaluation](EVAL.md) · [Execution milestones](docs/MILESTONES.md)

Plan-Status: complete

## Plan identity and scope

- **Plan ID:** `CLSP-PLAN-001` (stable for this repository-purpose plan).
- **Business reference:** none was supplied or authorized in this task packet; this plan follows [PURPOSE.md](PURPOSE.md).
- **Observed base:** `7968dce571ad29038f21675005eff8434f13fe11`.
- **Plan scope:** `start.sh`, `run_loop.py`, `jobs/`, `tests/`, and user-facing behavior claims in `README.md`.
- Reuse this plan and its Work IDs while its purpose and acceptance evidence remain valid. Reassess only when the purpose or constraints change, a milestone passes or fails, scoped evidence changes a plan assumption, or a link/ID is invalidated. Compare changes from the observed base only within the plan scope; if that base is unavailable, inspect the scoped files directly.

## Purpose and destination

The durable purpose, destination, and outcomes are owned by [the long-term plan](docs/GOAL_LONG_TERM.md#purpose-and-destination). This ORDER keeps the Plan ID, short-term sequencing, and current stop assessment.

## Current state and gap

- `start.sh` checks prerequisites, downloads the driver and sample job into `try-loop/`, retries the driver once on failure, and reports expected artifacts. `tests/test_start_retry.py` now covers retry behavior and the real launcher success path; MS-001 evidence confirms the sample artifacts, successful result record, and `try-loop/` write boundary with local stubs.
- `run_loop.py` runs jobs sequentially, invokes configured tests after a successful Codex command, records outcomes in JSONL, and uses a temporary prompt file. `tests/test_run_loop.py` now covers discovery, a mocked success record, and real-subprocess success, Codex failure, and test failure cases; MS-002 evidence confirms the JSONL fields, continuation and stop behavior, and prompt cleanup with local stubs.
- `README.md` describes setup, outputs, and filesystem effects. [MS-003 Evidence](docs/MILESTONES.md#ms-003-evidence) maps each scoped claim to its source or test observation; the only verified contradiction (curl missing from the prerequisite list) is corrected, and real Codex/network behavior stays labeled unverified.

## Plan nodes and exit

| Plan ID | Outcome | Work IDs |
| --- | --- | --- |
| `CLSP-PLAN-001` | Reproducibly verify the one-command setup, bounded effects, test behavior, result record, and matching user instructions. | `MS-001-W1`, `MS-002-W1`, `MS-003-W1` |

1. [MS-001](docs/MILESTONES.md#ms-001-verify-the-one-command-success-path-locally) is complete: the real launcher success path and workspace boundary passed with local fixtures.
2. [MS-002](docs/MILESTONES.md#ms-002-verify-driver-results-and-failure-behavior) is complete: real subprocess success and failure, records, stop behavior, and prompt cleanup passed with local stubs.
3. [MS-003](docs/MILESTONES.md#ms-003-reconcile-readme-claims-with-verified-behavior) is complete: scoped README claims are mapped to sources and MS-001/MS-002 evidence, with the corrected prerequisite claim recorded.

The exit condition is defined in [the long-term plan](docs/GOAL_LONG_TERM.md#exit) and is now reached: all three outcomes have revision-tied evidence. A new plan wave needs a fresh authorization; do not infer product acceptance from this planning update or from a passing structure check.

## Current stop assessment

- MS-001-W1, MS-002-W1, and MS-003-W1 passed their acceptances; see [MS-001 Evidence](docs/MILESTONES.md#ms-001-evidence), [MS-002 Evidence](docs/MILESTONES.md#ms-002-evidence), and [MS-003 Evidence](docs/MILESTONES.md#ms-003-evidence).
- The plan exit is reached and no ready Work remains; GOAL publishes `Active Goal: none` until a new authorized wave supplies the next outcome.
- Real Codex CLI and network download behavior remain unobserved everywhere (local stubs); observing them is outside this plan's authorization.
