# Long-term plan

[Evaluation](EVAL.md) · [Execution milestones](docs/MILESTONES.md)

Plan-Status: in_progress

## Plan identity and scope

- **Plan ID:** `CLSP-PLAN-001` (stable for this repository-purpose plan).
- **Business reference:** none was supplied or authorized in this task packet; this plan follows [PURPOSE.md](PURPOSE.md).
- **Observed base:** `7968dce571ad29038f21675005eff8434f13fe11`.
- **Plan scope:** `start.sh`, `run_loop.py`, `jobs/`, `tests/`, and user-facing behavior claims in `README.md`.
- Reuse this plan and its Work IDs while its purpose and acceptance evidence remain valid. Reassess only when the purpose or constraints change, a milestone passes or fails, scoped evidence changes a plan assumption, or a link/ID is invalidated. Compare changes from the observed base only within the plan scope; if that base is unavailable, inspect the scoped files directly.

## Purpose and destination

Maintain a one-command Codex starter whose setup, bounded effects, test behavior, and result record are reproducibly verified. The destination is a tested setup-to-result path for the sample job, with failure handling and user instructions matching observed filesystem effects. Jobs run sequentially.

## Current state and gap

- `start.sh` checks prerequisites, downloads the driver and sample job into `try-loop/`, retries the driver once on failure, and reports expected artifacts. `tests/test_start_retry.py` currently tests retry behavior with a stub Python and empty downloads; the real launcher success path and write boundary remain unverified.
- `run_loop.py` runs jobs sequentially, invokes configured tests after a successful Codex command, records outcomes in JSONL, and uses a temporary prompt file. `tests/test_run_loop.py` checks discovery and a success record with mocked shell calls; real subprocess failure cases and prompt cleanup remain unverified.
- `README.md` describes setup, outputs, and filesystem effects. The sample path and driver failure evidence are needed to verify those claims, including transient prompt-file behavior.

## Plan nodes and exit

| Plan ID | Outcome | Work IDs |
| --- | --- | --- |
| `CLSP-PLAN-001` | Reproducibly verify the one-command setup, bounded effects, test behavior, result record, and matching user instructions. | `MS-001-W1`, `MS-002-W1`, `MS-003-W1` |

1. Complete [MS-001](docs/MILESTONES.md#ms-001-verify-the-one-command-success-path-locally): exercise the real launcher with local fixtures and capture success and workspace evidence.
2. After MS-001 passes, complete [MS-002](docs/MILESTONES.md#ms-002-verify-driver-results-and-failure-behavior): exercise real subprocess success and failure, records, stop behavior, and prompt cleanup.
3. After MS-001 and MS-002 pass, complete [MS-003](docs/MILESTONES.md#ms-003-reconcile-readme-claims-with-verified-behavior): reconcile scoped README claims against source and observed evidence.

The plan exits when all three milestone acceptance conditions have revision-tied evidence and the scoped README claims match verified behavior. Keep `Plan-Status: in_progress` until then; do not infer product acceptance from this planning update or from a passing structure check.

## Current stop assessment

- The supplied revision has no milestone runtime evidence beyond the observations recorded above; all three acceptance results remain pending. Recent care-run status does not establish product acceptance.
- No product execution or stop record tied to this revision was supplied, so the product-work stop cause is unknown.
- Restart with `MS-001-W1` when an active Task Packet authorizes that implementation work. Keep later Work pending until its listed evidence passes.
