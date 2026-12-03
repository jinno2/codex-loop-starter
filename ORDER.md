# Long-term plan

[評価](EVAL.md) · [Execution milestones](docs/MILESTONES.md)

Plan-Status: in_progress

## Purpose and destination

[README.md](README.md) describes a small, free starter that takes a user from a single command through Codex CLI implementation, testing, and a recorded result. The destination is a reproducible setup-to-result path for the sample job, with tested failure handling and user instructions that match the observed filesystem effects. The starter runs jobs sequentially.

## Current state and gap

- [start.sh](start.sh) checks tools, downloads the driver and [sample job](jobs/example-job.md) into `try-loop/`, retries the driver once on failure, and reports the expected artifacts and log location. The existing [launcher tests](tests/test_start_retry.py) cover retry control with a stub Python and empty downloads. They leave the real success path and its write boundary unverified.
- [run_loop.py](run_loop.py) runs jobs sequentially, invokes the configured tests after a successful Codex command, records each outcome in JSONL, and uses a temporary prompt file. The existing [driver tests](tests/test_run_loop.py) check unittest discovery and a success record with mocked shell calls. Real subprocess failure cases and prompt cleanup still need evidence.
- The README describes the setup, prerequisites, outputs, and filesystem effects. The test results for the full sample path and the driver's failure behavior are needed to reconcile those claims. In particular, compare the README's filesystem wording with the driver's temporary prompt write and the scope of the local stub observations.

## Sequence and exit

1. Start with [MS-001](docs/MILESTONES.md#ms-001-verify-the-one-command-success-path-locally). Use about 30 minutes to exercise the real launcher with local fixtures and capture the success record and filesystem evidence.
2. Proceed to [MS-002](docs/MILESTONES.md#ms-002-verify-driver-results-and-failure-behavior) once MS-001's temporary-directory fixture approach is verified. Exercise real subprocess success, failure, logging, and cleanup.
3. Evaluate [MS-003](docs/MILESTONES.md#ms-003-reconcile-readme-claims-with-verified-behavior) once both sets of behavior evidence exist. Correct any discrepancy in the user instructions and recheck the resulting claims.

The plan exits when all milestone acceptance criteria have evidence and the README accurately describes the one-command path within the verified scope. Assess the existing purpose before considering another increment. Record `Plan-Status: achieved` only when evidence also establishes the overall purpose.

## Current stop assessment

- **Observation, 2026-12-03 UTC.** The owner instruction reports `last_execution: null` and `reason: unknown`. The local `origin/main` snapshot at `dc98cca657f9bfcfe21cae55e1cf72322f51076a` contains the prior plan review. The [run rules](LOOP.md), milestone evidence, and application and test history identify no execution or failure for this stop. The two reported recent care runs ended normally. Those are planning-maintenance results. The stop cause remains **unknown**.
- **Decision.** Maintain the destination, milestone order, and exit conditions. The success-path and write-boundary evidence is still missing, and all three milestones remain `planned`. This review adds evaluation instructions and uses test discovery rooted at `tests/` so the repository suite can run despite a separate `tests` package on the host's Python path.
- **Dependencies and restart.** MS-001 has no external service dependency when run with local stubs. When the existing authority permits implementation work, start with MS-001 and capture the evidence defined in [the milestones](docs/MILESTONES.md). MS-002 and MS-003 continue to depend on the preceding evidence. Diagnosing the stop requires a control-plane execution or stop record tied to this repository and revision. Acceptance of any original stopped task requires its identity and acceptance evidence. Both remain unverified.
