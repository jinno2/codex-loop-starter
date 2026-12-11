# Execution milestones

[Long-term plan](../ORDER.md) · [Evaluation](../EVAL.md)

## MS-001: Verify the one-command success path locally

Outcome: The real `start.sh` success path produces the sample result, and the test verifies the workspace write boundary.
Acceptance: Run `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` with the new success-path case collected. Confirm that the script reaches its success message, the sample artifacts exist, `try-loop/results/log.jsonl` records a successful sample job with a passing test command, and a before/after listing shows no new paths elsewhere in the temporary workspace.
Evidence: pending. The existing launcher tests cover retry with a stub Python and empty downloads.
Status: planned
Depends: Local shell and Python with temporary-directory fixtures.
Next: In about 30 minutes, wire stub curl to the checked-in driver and sample job and stub Codex to write deterministic sample and test files. Run the real launcher with real Python, then assert the output, JSONL record, and workspace listing.

### Work MS-001-W1

Status: ready
Task: Add a success-path case to `tests/test_start_retry.py` that runs the real `start.sh` with a stub `curl` serving the checked-in `run_loop.py` and `jobs/example-job.md`, and a stub `codex` writing deterministic sample and test files; record the result in the MS-001 Evidence line.
Acceptance: `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` collects and passes the new case; it asserts the success message, sample artifacts, a successful `try-loop/results/log.jsonl` record, and no new paths outside `try-loop/` in the temporary workspace.

## MS-002: Verify driver results and failure behavior

Outcome: Local subprocess cases cover successful job execution, failure handling, result records, and temporary prompt cleanup.
Acceptance: Run `python3 -m unittest discover -s tests -p 'test_run_loop.py' -v` with the new cases collected. Verify the JSONL fields and exit behavior for success, Codex failure, and test failure, including the default stop before the next job and prompt cleanup.
Evidence: pending. The existing driver tests cover test discovery and the mocked success record.
Status: planned
Depends: The temporary-directory fixture approach verified in MS-001.
Next: Reuse the fixture approach with deterministic command exits and verify the records, skipped work, and removed prompt files.

## MS-003: Reconcile README claims with verified behavior

Outcome: The one-line setup instructions, prerequisites, filesystem description, generated artifacts, and retry guidance match the established behavior.
Acceptance: Review [README.md](../README.md) against [start.sh](../start.sh), [run_loop.py](../run_loop.py), and the MS-001 and MS-002 results. Run `python3 -m unittest discover -s tests -v`. Confirm that repository-relative references resolve, artifact paths match the temporary test workspace, and each scoped claim has a source or explicit test evidence.
Evidence: pending. Source files are available and the end-to-end evidence depends on MS-001 and MS-002.
Status: planned
Depends: MS-001 and MS-002.
Next: Use the two milestones' evidence to correct any mismatched README claim and check the resulting instructions.
