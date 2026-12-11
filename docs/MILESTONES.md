# Execution milestones

[Long-term plan](../ORDER.md) · [Evaluation](../EVAL.md) · [Current goal](GOAL.md) · [Worker instructions](DOT.md)

Plan assessment base: `7968dce571ad29038f21675005eff8434f13fe11`.

## Plan ID and Work ID

| Plan ID | Plan node | Work IDs |
| --- | --- | --- |
| `CLSP-PLAN-001` | [Reproducibly verify the one-command setup-to-result path](../ORDER.md#purpose-and-destination) | `MS-001-W1`, `MS-002-W1`, `MS-003-W1` |

Every work card below refers to this plan. Status is current planning state: `ready` work can be selected when its dependencies and the active Task Packet permit it; `pending` work remains blocked on its listed evidence.

## MS-001: Verify the one-command success path locally

Outcome: The real `start.sh` success path produces the sample result, and a collected test verifies the workspace write boundary.
Acceptance: Run `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` with the success-path case collected. Confirm the success message, expected sample artifacts, a successful `try-loop/results/log.jsonl` entry with a passing test command, and a before/after listing showing no added paths outside `try-loop/` in the temporary workspace.
Evidence: pending; existing tests cover retry with a stub Python and empty downloads.
Status: planned
Depends: Local shell and Python with temporary-directory fixtures.
Next: [MS-001-W1](#work-ms-001-w1).

### Work MS-001-W1

Status: ready
Task: Add a success-path test in `tests/test_start_retry.py`. Run the real `start.sh` and Python in a temporary workspace; have stub `curl` serve the checked-in `run_loop.py` and `jobs/example-job.md`, and stub `codex` create deterministic sample and test files. Record observed results in the MS-001 Evidence line.
Plan Ref: CLSP-PLAN-001
Goal/output: A passing regression case for launcher success and its write boundary.
Inputs and scope: `start.sh`, `run_loop.py`, `jobs/example-job.md`, and `tests/test_start_retry.py`; temporary workspace only.
Acceptance: The named unittest command collects and passes the new case; assertions cover success output, expected artifacts, successful JSONL record with test exit 0, and no paths added outside `try-loop/`.
Verification/evidence: Run the named test command; preserve the observed assertions and result in this card's MS-001 Evidence line.
Depends: None; requires local shell and Python. No network or real Codex invocation.
Owner/write boundary: Repository worker under the active Task Packet; edit only the test and this card's evidence.
Wait/failure/restart: Keep status waiting if fixture prerequisites or authorization are missing. On failure, record the failing assertion and retry only after changing the cause; reuse the Work ID.
Conditional not-needed: Not applicable; the sample success path is part of the stated purpose.

## MS-002: Verify driver results and failure behavior

Outcome: Local subprocess cases cover successful job execution, Codex failure, test failure, result records, default stop behavior, and temporary prompt cleanup.
Acceptance: Run `python3 -m unittest discover -s tests -p 'test_run_loop.py' -v` with the new cases collected. Verify JSONL fields and exit behavior for success, Codex failure, and test failure, including stopping before the next job and removing prompt files.
Evidence: pending; current driver tests use mocked shell calls for the success record.
Status: planned
Depends: MS-001-W1 passes and its temporary-directory fixture approach is available.
Next: [MS-002-W1](#work-ms-002-w1), after its dependency passes.

### Work MS-002-W1

Status: pending
Task: Add deterministic real-subprocess cases to `tests/test_run_loop.py` for success, Codex failure, and test failure; verify result records, stop behavior, and prompt cleanup.
Plan Ref: CLSP-PLAN-001
Goal/output: Regression evidence for driver outcomes and failure cleanup.
Inputs and scope: `run_loop.py` and `tests/test_run_loop.py`; temporary directories and local stub commands only.
Acceptance: The named unittest command collects and passes all three cases; each case asserts its JSONL status/exit fields, expected continuation or stop behavior, and absence of leftover prompt files.
Verification/evidence: Run the named command and put its collected case/result summary in this card's MS-002 Evidence line.
Depends: MS-001-W1 must pass; use its verified temporary-workspace pattern.
Owner/write boundary: Repository worker under the active Task Packet; edit only the driver test and this card's evidence unless a test exposes a directly related driver defect.
Wait/failure/restart: Keep pending until MS-001-W1 passes. Preserve failure observations and retry only after changing the cause; reuse the Work ID.
Conditional not-needed: Not applicable; failure behavior and cleanup are part of the stated purpose.

## MS-003: Reconcile README claims with verified behavior

Outcome: The one-line setup, prerequisites, filesystem description, generated artifacts, and retry guidance match established behavior.
Acceptance: Compare `README.md` against `start.sh`, `run_loop.py`, `jobs/example-job.md`, and passing MS-001/MS-002 evidence. Run `python3 -m unittest discover -s tests -v`; confirm local references resolve, artifact paths match the tested workspace, and each scoped claim maps to a source or explicit test observation. Keep real Codex/network behavior labeled unobserved when using local stubs.
Evidence: pending; dependent runtime evidence is not yet present.
Status: planned
Depends: MS-001-W1 and MS-002-W1 pass.
Next: [MS-003-W1](#work-ms-003-w1), after both dependencies pass.

### Work MS-003-W1

Status: pending
Task: Build a concise claim-to-source/evidence map for the scoped README instructions; correct only claims contradicted by verified behavior and record the result in the MS-003 Evidence line.
Plan Ref: CLSP-PLAN-001
Goal/output: User instructions whose tested and source-backed claims agree with the starter's observed behavior.
Inputs and scope: `README.md`, `start.sh`, `run_loop.py`, `jobs/example-job.md`, and the MS-001/MS-002 evidence; edit README only when a mismatch is demonstrated.
Acceptance: After dependencies pass, the full unittest command passes; local links and artifact paths resolve; every scoped claim has a cited source or test observation; any remaining unobserved real Codex/network behavior is stated as unverified.
Verification/evidence: Run the named full-suite command and record the revision, claim comparison, and result in the MS-003 Evidence line.
Depends: MS-001-W1 and MS-002-W1 must pass.
Owner/write boundary: Repository worker under the active Task Packet; keep changes to README and this card's evidence.
Wait/failure/restart: Keep pending while prerequisite evidence is absent. Record mismatches and their source; resume with this same Work ID after dependencies pass.
Conditional not-needed: Not applicable; matching user instructions are part of the stated purpose.

## Completion and replanning

Keep a milestone `planned` until its acceptance evidence is revision-tied and verified. A work card is `done` only after its acceptance and applicable delivery gates pass. Reuse successful evidence for unchanged inputs. New evidence that changes one Work assumption updates that Work and its dependents; do not replace the Plan ID or unrelated Work IDs. Record runtime logs and raw evidence in their existing runtime locations, not as a running diary here.
