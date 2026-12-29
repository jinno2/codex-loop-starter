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
Evidence: `python3 -m unittest discover -s tests -p 'test_run_loop.py' -v` passed with 5 tests, including the three real-subprocess cases; see [MS-002 Evidence](#ms-002-evidence).
Status: complete
Depends: MS-001-W1 passes (satisfied; see [MS-001 Evidence](#ms-001-evidence)) and its temporary-directory fixture approach is available.
Next: [MS-003-W1](#work-ms-003-w1), after its dependencies pass.

### Work MS-002-W1

Status: done
Task: Add deterministic real-subprocess cases to `tests/test_run_loop.py` for success, Codex failure, and test failure; verify result records, stop behavior, and prompt cleanup.
Acceptance: The named unittest command collects and passes all three cases; each case asserts its JSONL status/exit fields, expected continuation or stop behavior, and absence of leftover prompt files.

## MS-002-W1 supporting details

Plan Ref: CLSP-PLAN-001
Goal/output: Regression evidence for driver outcomes and failure cleanup.
Inputs and scope: `run_loop.py` and `tests/test_run_loop.py`; temporary directories and local stub commands only.
Metadata: `REPO_METADATA.json` short_term `source_hash` is `git hash-object docs/MILESTONES.md` at this commit; long_term `source_hash` is `git hash-object docs/GOAL_LONG_TERM.md`.
Verification/evidence: Run the named command and put its collected case/result summary in this card's MS-002 Evidence line.
Depends: MS-001-W1 must pass; use its verified temporary-workspace pattern.
Owner/write boundary: Repository worker under the active Task Packet; edit only the driver test and this card's evidence unless a test exposes a directly related driver defect. The plan records that carry the MS-002 result (`ORDER.md`, `docs/GOAL.md`, `docs/DOT.md`, `docs/GOAL_LONG_TERM.md`, `REPO_METADATA.json`, `docs/llm-wiki/relations.md`) follow.
Wait/failure/restart: The MS-001-W1 dependency is satisfied. Preserve failure observations and retry only after changing the cause; reuse the Work ID.
Conditional not-needed: Not applicable; failure behavior and cleanup are part of the stated purpose.

### MS-002 Evidence

Verification: `python3 -m unittest discover -s tests -p 'test_run_loop.py' -v` — exit 0, 5 tests passed at the final revision of this change (recovered from candidate `2c191d8fb25e52bdd29598a9a06f3d2627ef9ecd` of run 20261228-014933-968980; the raw command output with the final commit SHA is retained in the verification run's proof artifact). The three `RunLoopSubprocessTests` cases ran the checked-in `run_loop.py` as a subprocess over two jobs with a stub `codex` and a real inner `python3 -m unittest` run. Success recorded two `green` records (`codex_exit` 0, `test_exit` 0), exited 0 and continued to the second job. Codex failure recorded one `codex_fail` record (`codex_exit` 7, `test_exit` null), exited 1 and ran neither the test command nor the second job. Test failure recorded one `test_fail` record (`codex_exit` 0, `test_exit` 1), exited 1 and stopped before the second job. Each case confirmed that the temporary prompt file existed during the run and that no prompt file remained afterwards. Real Codex and network behavior remain unobserved (local stubs).
Test source: `tests/test_run_loop.py` sha256: `318a5ff486007ae446a47430d36714da190b95074d3b87409bfcc83376f3d47b` (`sha256sum tests/test_run_loop.py` at the final revision).

## MS-003: Reconcile README claims with verified behavior

Outcome: The one-line setup, prerequisites, filesystem description, generated artifacts, and retry guidance match established behavior.
Acceptance: Compare `README.md` against `start.sh`, `run_loop.py`, `jobs/example-job.md`, and passing MS-001/MS-002 evidence. Run `python3 -m unittest discover -s tests -v`; confirm local references resolve, artifact paths match the tested workspace, and each scoped claim maps to a source or explicit test observation. Keep real Codex/network behavior labeled unobserved when using local stubs.
Evidence: claim-to-source/evidence map produced and the one contradicted prerequisite claim corrected; see [MS-003 Evidence](#ms-003-evidence).
Status: complete
Depends: MS-001-W1 and MS-002-W1 pass (both satisfied; see [MS-001 Evidence](#ms-001-evidence) and [MS-002 Evidence](#ms-002-evidence)).

### Work MS-003-W1

Status: done
Task: Build a concise claim-to-source/evidence map for the scoped README instructions; correct only claims contradicted by verified behavior and record the result in the MS-003 Evidence line.
Acceptance: After dependencies pass, the full unittest command passes; local links and artifact paths resolve; every scoped claim has a cited source or test observation; any remaining unobserved real Codex/network behavior is stated as unverified.

## MS-003-W1 supporting details

Plan Ref: CLSP-PLAN-001
Goal/output: User instructions whose tested and source-backed claims agree with the starter's observed behavior.
Inputs and scope: `README.md`, `start.sh`, `run_loop.py`, `jobs/example-job.md`, and the MS-001/MS-002 evidence; edit README only when a mismatch is demonstrated.
Verification/evidence: Run the named full-suite command and record the revision, claim comparison, and result in the MS-003 Evidence line.
Depends: MS-001-W1 and MS-002-W1 must pass (both satisfied).
Owner/write boundary: Repository worker under the active Task Packet; keep changes to README and this card's evidence.
Wait/failure/restart: Prerequisite evidence was present and the Work completed under an active Task Packet; reuse this Work ID only if new evidence reopens it.
Conditional not-needed: Not applicable; matching user instructions are part of the stated purpose.

### MS-003 Evidence

Verification: `python3 -m unittest discover -s tests -v` — exit 0, 8 tests passed at the final revision of this change (raw output with the commit SHA retained in the run's proof artifact). Real Codex and network download behavior remain unobserved (local stubs); claims that depend on them are marked unverified below.

Claim map (scoped `README.md` claims → source or test observation):

| README claim | Source / evidence |
| --- | --- |
| One-liner downloads and runs `start.sh` from `main` | [start.sh](../start.sh) `BRANCH=main` and the raw URL match `origin` (`jinno2/codex-loop-starter`); `main` and `engineer` branch refs exist on origin (`git ls-remote`); MS-001 exercised the launcher through a stub `curl`. |
| `try-loop/` is created | start.sh `DIR=try-loop` + `mkdir -p "$DIR/jobs" "$DIR/results"`; MS-001 Evidence confirms the boundary. |
| Codex implements the sample (character-count tool) | The prompt in `jobs/example-job.md` requests it; real Codex output is unverified (stubs only). |
| Tests run automatically and are recorded in `try-loop/results/log.jsonl` | `run_loop.py` DEFAULTS (`test_command`, `results_log`) and its post-success test invocation plus JSONL append; MS-002 Evidence confirms the record fields. |
| Created artifacts are `try-loop/counter.py` (+ `test_counter.py`) | `jobs/example-job.md` requests them and start.sh's completion message reports them; MS-001 verified the paths and message with deterministic stub artifacts. Actual artifact content from real Codex: unverified. |
| Folder can be deleted after checking | MS-001 Evidence: no added paths outside `try-loop/`. |
| Prerequisites | Corrected: README claimed two, but start.sh checks `codex`, `python3`/`python`, **and `curl`**, exiting when `curl` is missing; README now lists curl as a third prerequisite. |
| Windows guidance (WSL / Git Bash) | User guidance; untested on Windows — unverified. |
| Only `try-loop/` is touched; other files untouched | MS-001 Evidence (stub Codex); `run_loop.py` runs commands with `cwd` set to the `try-loop/` copy; real Codex writes outside the workspace sandbox are unobserved. |
| Retry guidance | README makes no retry claim; start.sh retries the driver once and the final failure/success messages are covered by `test_retries_once_and_succeeds` and `test_stops_after_two_failures`. |

No other scoped claim contradicted verified behavior, so no other README change was made. The README's linked targets (`raw.githubusercontent.com/.../main/start.sh`, `github.com/openai/codex`, the `engineer` branch) resolve.

## Completion and replanning

Keep a milestone `planned` until its acceptance evidence is revision-tied and verified. A work card is `done` only after its acceptance and applicable delivery gates pass. Reuse successful evidence for unchanged inputs. New evidence that changes one Work assumption updates that Work and its dependents; do not replace the Plan ID or unrelated Work IDs. Record runtime logs and raw evidence in their existing runtime locations, not as a running diary here.
