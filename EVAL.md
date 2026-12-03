# Evaluation

[計画](ORDER.md) · [Acceptance criteria](docs/MILESTONES.md)

Use the milestone acceptance conditions with evidence tied to the tested Git revision. Check the exit status, the tests actually collected, and the relevant artifacts. The existing suite can establish its own regression checks while the additional milestone outcomes remain unconfirmed.

| Outcome | Procedure and expected result source | Pass | Fail | Unconfirmed |
| --- | --- | --- | --- | --- |
| [MS-001](docs/MILESTONES.md#ms-001-verify-the-one-command-success-path-locally) | Run the launcher acceptance command in the milestone with the real [start.sh](start.sh) and local stubs. Compare the files against the [sample job](jobs/example-job.md) and the JSONL entry against [run_loop.py](run_loop.py). Compare the workspace listing before and after the run. | A collected success-path case demonstrates the success message, sample outputs, successful record, and expected write boundary. | The observed exit, outputs, record, or workspace changes contradict the acceptance criteria. | The fixture or collected case is missing, or the result and workspace comparison are unavailable. A stubbed Python exit alone leaves this outcome unconfirmed. |
| [MS-002](docs/MILESTONES.md#ms-002-verify-driver-results-and-failure-behavior) | Run the driver acceptance command in the milestone with real subprocess execution and deterministic stub outcomes. Compare records, stop behavior, and prompt cleanup against the defaults and handling in [run_loop.py](run_loop.py). | The log, exit and continuation observations, and temporary prompt checks match the expected result for each case. | A case records the wrong outcome, runs work that should stop, or leaves a prompt file behind. | A required case did not run, or the subprocess, log, or cleanup evidence is missing. |
| [MS-003](docs/MILESTONES.md#ms-003-reconcile-readme-claims-with-verified-behavior) | Compare [README.md](README.md) with both scripts, the sample job, and the MS-001 and MS-002 evidence. Run the repository suite using the milestone command. Record the source or case for each claim and check local links and paths. | The collected suite passes and every scoped claim matches its source and required runtime evidence. | A claim contradicts its source or observed behavior, a local reference is broken, or a required case fails. | A prerequisite milestone is unconfirmed, a claim still lacks evidence, or the suite did not run. A local stub run leaves real Codex and network behavior unobserved. |

An unmeasured count is unknown. Record zero only when the relevant check ran and observed zero, such as a before/after listing with zero added paths outside `try-loop/` in the fixture workspace. Track transient prompt creation and cleanup separately when evaluating the filesystem description. A test command that collects zero tests leaves the corresponding behavior unconfirmed.

At start, restart, and acceptance, review the current plan and evidence together.

- **Pass:** Record the revision, command or source comparison, and relevant output in the milestone evidence. Advance dependent work once its prerequisites pass under the existing authority.
- **Fail:** Record the observed mismatch and revise the next action to fix it and rerun the affected check.
- **Unconfirmed:** Record what is missing and how to obtain it. Continue independent checks that are authorized. Keep dependent work waiting for the relevant evidence or authority.

Evaluate the latest stop from the existing control-plane observation and repository evidence described in [the plan](ORDER.md#current-stop-assessment). An absent execution record leaves the cause unknown. A passing structure check or successful care run establishes only the corresponding check or care result.
