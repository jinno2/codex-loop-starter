# Execution milestones

[Short-term plan](../ORDER.md) · [Long-term plan](GOAL_LONG_TERM.md) · [Evaluation](../EVAL.md) · [Current goal](GOAL.md) · [Worker instructions](DOT.md)

Plan assessment base: `7968dce571ad29038f21675005eff8434f13fe11`.

## Plan ID and Work ID

| Plan ID | Plan node | Work IDs |
| --- | --- | --- |
| `CLSP-PLAN-001` | [Reproducibly verify the one-command setup-to-result path](../ORDER.md#purpose-and-destination) | `MS-001-W1`, `MS-002-W1`, `MS-003-W1` |

Every work card below refers to this plan. Status is current planning state: `ready` work can be selected when its dependencies and the active Task Packet permit it; `pending` work remains blocked on its listed evidence.

## MS-001: Verify the one-command success path locally

Outcome: The real `start.sh` success path produces the sample result within the intended workspace boundary.
Acceptance: The MS-001 work acceptance below passes, showing the sample outputs and successful result record while limiting persistent workspace changes to `try-loop/`.
Evidence: `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` passed with 3 tests, including the real-launcher success path; see [MS-001 Evidence](#ms-001-evidence).
Status: complete
Depends: Local shell and Python with temporary-directory fixtures.
Next: [MS-002-W1](#work-ms-002-w1), after its dependency passes.

Work mapping: CLSP-PLAN-001 → MS-001-W1.

### Work MS-001-W1

Status: done
Task: In `tests/test_start_retry.py`, add a success-path case that runs the real `start.sh` and Python in a temporary workspace, serves checked-in `run_loop.py` and `jobs/example-job.md` through stub `curl`, and uses stub `codex` to create deterministic sample and test files.
Acceptance: `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` collects and passes the success-path case; it verifies the success message, expected sample artifacts, a successful `try-loop/results/log.jsonl` record with test exit 0, and no added paths outside `try-loop/` in the temporary workspace.
Owner/write boundary: `tests/test_start_retry.py` and this card's evidence lines; the plan records that carry the MS-001 result (`ORDER.md`, `docs/GOAL.md`, `docs/DOT.md`, `docs/GOAL_LONG_TERM.md`, `REPO_METADATA.json`, `docs/llm-wiki/relations.md`) follow, and `.gitignore` gains only the `output/` entry that keeps transient run proof out of version control.

### MS-001 Evidence

Verification: `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` — exit 0, 3 tests passed. `test_real_start_success_path_uses_try_loop_only` ran the checked-in launcher with real Python in a temporary workspace, verified the checked-in downloads, the generated sample files, a `green` JSONL record with `test_exit` 0, and no workspace path outside `try-loop/`. Real Codex and network behavior remain unobserved (local stubs).
Test source: `tests/test_start_retry.py` sha256: `b1dfcc2cc092c1448d4d2a028c340143183507c7fb697129cb40f566dba8abfa` (`sha256sum tests/test_start_retry.py` at this commit).

## MS-002: Verify driver results and failure behavior

Outcome: Local subprocess cases cover successful job execution, Codex failure, test failure, result records, default stop behavior, and temporary prompt cleanup.
Acceptance: Run `python3 -m unittest discover -s tests -p 'test_run_loop.py' -v` with the new cases collected. Verify JSONL fields and exit behavior for success, Codex failure, and test failure, including stopping before the next job and removing prompt files.
Evidence: pending; current driver tests use mocked shell calls for the success record.
Status: planned
Depends: MS-001-W1 passes (satisfied; see [MS-001 Evidence](#ms-001-evidence)) and its temporary-directory fixture approach is available.
Next: [MS-002-W1](#work-ms-002-w1), after its dependency passes.

### Work MS-002-W1

Status: ready
Task: Add deterministic real-subprocess cases to `tests/test_run_loop.py` for success, Codex failure, and test failure; verify result records, stop behavior, and prompt cleanup.
Acceptance: The named unittest command collects and passes all three cases; each case asserts its JSONL status/exit fields, expected continuation or stop behavior, and absence of leftover prompt files.

## MS-002-W1 supporting details

Plan Ref: CLSP-PLAN-001
Goal/output: Regression evidence for driver outcomes and failure cleanup.
Inputs and scope: `run_loop.py` and `tests/test_run_loop.py`; temporary directories and local stub commands only.
Metadata: `REPO_METADATA.json` short_term `source_hash` is `git hash-object docs/MILESTONES.md` at this commit; long_term `source_hash` is `git hash-object docs/GOAL_LONG_TERM.md`.
Verification/evidence: Run the named command and put its collected case/result summary in this card's MS-002 Evidence line.
Depends: MS-001-W1 must pass; use its verified temporary-workspace pattern.
Owner/write boundary: Repository worker under the active Task Packet; edit only the driver test and this card's evidence unless a test exposes a directly related driver defect.
Wait/failure/restart: The MS-001-W1 dependency is satisfied. Preserve failure observations and retry only after changing the cause; reuse the Work ID.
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
