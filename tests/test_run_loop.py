import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run_loop

REPOSITORY = Path(__file__).resolve().parents[1]

# The fixtures below run the real driver and a real inner `python3 -m unittest`
# in a temporary workspace. Instrumentation of the outer test runner must not
# leak into that workspace, or the inner run would report to the outer runner.
ISOLATED_ENV_KEYS = (
    "AIHUB_TEST_REPORT_DIR",
    "PYTEST_ADDOPTS",
    "PYTHONHOME",
    "PYTHONPATH",
    "PYTHONSTARTUP",
)

# Records every prompt file path the stub codex received, and refuses to run
# when the driver's temporary prompt file is absent.
CODEX_STUB_PREFIX = (
    "#!/bin/sh\n"
    "set -eu\n"
    "prompt=$1\n"
    '[ -f "$prompt" ] || { echo "prompt file missing: $prompt" >&2; exit 90; }\n'
    'n=0; [ ! -f "$CODEX_COUNT" ] || n=$(cat "$CODEX_COUNT")\n'
    'n=$((n + 1)); echo "$n" > "$CODEX_COUNT"\n'
    'printf \'%s\\n\' "$prompt" >> "$PROMPT_PATHS"\n'
    'cp "$prompt" "$OBSERVED_DIR/prompt-$n.md"\n'
)


def fixture_env():
    return {key: value for key, value in os.environ.items() if key not in ISOLATED_ENV_KEYS}


class RunLoopDefaultTests(unittest.TestCase):
    @patch.dict(os.environ, {"AIHUB_TEST_REPORT_DIR": "outer-reports"})
    def test_default_command_discovers_generated_top_level_test(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "test_counter.py").write_text(
                "import os, unittest\n"
                "class CounterTests(unittest.TestCase):\n"
                "    def test_count(self):\n"
                "        self.assertNotIn('AIHUB_TEST_REPORT_DIR', os.environ)\n"
                "        self.assertEqual(len('hello'), 5)\n",
                encoding="utf-8",
            )

            result = run_loop.subprocess.run(
                run_loop.DEFAULTS["test_command"],
                shell=True,
                cwd=root,
                env=fixture_env(),
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("Ran 1 test", result.stderr)

    def test_default_test_command_runs_unittest_after_successful_job(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            jobs = root / "jobs"
            jobs.mkdir()
            (jobs / "example.md").write_text("sample job", encoding="utf-8")

            with patch.object(run_loop, "HERE", root), patch.object(
                run_loop.sys, "argv", ["run_loop.py"]
            ), patch.object(
                run_loop, "run_shell", return_value=0
            ) as run_shell:
                result = run_loop.main()

            self.assertEqual(result, 0)
            self.assertEqual(run_shell.call_count, 2)
            self.assertEqual(
                run_shell.call_args_list[1].args[0],
                "python3 -m unittest discover -q",
            )
            records = [
                json.loads(line)
                for line in (root / "results/log.jsonl").read_text().splitlines()
            ]
            self.assertEqual(records[0]["status"], "green")
            self.assertEqual(records[0]["test_exit"], 0)


class RunLoopSubprocessTests(unittest.TestCase):
    """Real-subprocess driver cases: records, stop behavior, prompt cleanup."""

    CODEX_FAILURE_EXIT = 7
    PASSING_TEST_BODY = (
        "cat > test_generated.py <<'PY'\n"
        "import unittest\n"
        "\n"
        "\n"
        "class GeneratedTests(unittest.TestCase):\n"
        "    def test_generated(self):\n"
        "        self.assertEqual(1 + 1, 2)\n"
        "PY\n"
        "exit 0\n"
    )
    FAILING_TEST_BODY = (
        "cat > test_generated.py <<'PY'\n"
        "import unittest\n"
        "\n"
        "\n"
        "class GeneratedTests(unittest.TestCase):\n"
        "    def test_generated(self):\n"
        "        self.assertEqual(1 + 1, 3)\n"
        "PY\n"
        "exit 0\n"
    )

    def run_driver(self, codex_body):
        """Run the checked-in driver as a subprocess over two jobs."""
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            workspace = root / "workspace"
            jobs = workspace / "jobs"
            jobs.mkdir(parents=True)
            (workspace / "run_loop.py").write_bytes(
                (REPOSITORY / "run_loop.py").read_bytes()
            )
            job_texts = {}
            for name in ("a-first.md", "b-second.md"):
                job_texts[name] = f"# job {name}\n"
                (jobs / name).write_text(job_texts[name], encoding="utf-8")

            bindir = root / "bin"
            bindir.mkdir()
            codex = bindir / "codex"
            codex.write_text(CODEX_STUB_PREFIX + codex_body, encoding="utf-8")
            python = bindir / "python3"
            python.write_text(
                "#!/bin/sh\n"
                "printf '%s\\n' \"$*\" >> \"$PYTHON_CALLS\"\n"
                f"exec {sys.executable!r} \"$@\"\n",
                encoding="utf-8",
            )
            for command in (codex, python):
                command.chmod(0o755)

            prompts = root / "prompts"
            prompts.mkdir()
            observed = root / "observed"
            observed.mkdir()
            config = {
                "jobs_dir": "jobs",
                "codex_command": "codex {job_file}",
                "test_command": "python3 -m unittest discover -q",
                "results_log": "results/log.jsonl",
                "stop_on_fail": True,
            }
            (workspace / "config.json").write_text(
                json.dumps(config), encoding="utf-8"
            )

            env = fixture_env()
            env["PATH"] = f"{bindir}{os.pathsep}{os.environ['PATH']}"
            env["TMPDIR"] = str(prompts)
            env["PYTHONIOENCODING"] = "utf-8"
            env["CODEX_COUNT"] = str(root / "codex-count")
            env["PROMPT_PATHS"] = str(root / "prompt-paths")
            env["OBSERVED_DIR"] = str(observed)
            env["PYTHON_CALLS"] = str(root / "python-calls")

            result = subprocess.run(
                [sys.executable, "run_loop.py"],
                cwd=workspace,
                env=env,
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=False,
            )

            def lines(path):
                return path.read_text(encoding="utf-8").splitlines() if path.exists() else []

            log = workspace / "results" / "log.jsonl"
            prompt_paths = lines(root / "prompt-paths")
            return {
                "result": result,
                "records": [json.loads(line) for line in lines(log)],
                "codex_count": int(lines(root / "codex-count")[0]),
                "python_calls": lines(root / "python-calls"),
                "prompt_paths": prompt_paths,
                "leftover_prompt_paths": [
                    path for path in prompt_paths if Path(path).exists()
                ],
                "leftover_prompt_files": sorted(
                    path.name for path in prompts.iterdir()
                ),
                "observed_prompts": {
                    path.name: path.read_text(encoding="utf-8")
                    for path in sorted(observed.iterdir())
                },
                "job_texts": job_texts,
            }

    def assert_prompt_cleanup(self, run):
        # The stub only runs when the driver's temporary prompt file exists, so
        # a recorded path proves creation; the path and the temp directory must
        # both be empty of prompt files once the driver returned.
        self.assertTrue(run["prompt_paths"], "stub codex received no prompt file")
        self.assertEqual(run["leftover_prompt_paths"], [])
        self.assertEqual(run["leftover_prompt_files"], [])
        self.assertEqual(
            run["observed_prompts"]["prompt-1.md"],
            run["job_texts"]["a-first.md"],
        )

    def test_real_subprocess_success_records_green_and_continues(self):
        run = self.run_driver(self.PASSING_TEST_BODY)
        result = run["result"]

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("全ジョブ完了", result.stdout)
        # Continuation: the second job ran and both jobs ran their tests.
        self.assertIn("=== b-second.md ===", result.stdout)
        self.assertEqual(run["codex_count"], 2)
        self.assertEqual(run["python_calls"], ["-m unittest discover -q"] * 2)

        records = run["records"]
        self.assertEqual([record["job"] for record in records],
                         ["a-first.md", "b-second.md"])
        for record in records:
            self.assertEqual(record["status"], "green")
            self.assertEqual(record["codex_exit"], 0)
            self.assertEqual(record["test_exit"], 0)

        self.assert_prompt_cleanup(run)

    def test_real_subprocess_codex_failure_records_and_stops(self):
        run = self.run_driver(f"exit {self.CODEX_FAILURE_EXIT}\n")
        result = run["result"]

        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("失敗で停止", result.stdout)
        # Stop: the next job never started and the test command never ran.
        self.assertNotIn("=== b-second.md ===", result.stdout)
        self.assertEqual(run["codex_count"], 1)
        self.assertEqual(run["python_calls"], [])

        records = run["records"]
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["job"], "a-first.md")
        self.assertEqual(records[0]["status"], "codex_fail")
        self.assertEqual(records[0]["codex_exit"], self.CODEX_FAILURE_EXIT)
        self.assertIsNone(records[0]["test_exit"])

        self.assert_prompt_cleanup(run)

    def test_real_subprocess_test_failure_records_and_stops(self):
        run = self.run_driver(self.FAILING_TEST_BODY)
        result = run["result"]

        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("失敗で停止", result.stdout)
        # Stop: Codex succeeded and the real test run failed, so the next job
        # never started.
        self.assertNotIn("=== b-second.md ===", result.stdout)
        self.assertEqual(run["codex_count"], 1)
        self.assertEqual(run["python_calls"], ["-m unittest discover -q"])

        records = run["records"]
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["job"], "a-first.md")
        self.assertEqual(records[0]["status"], "test_fail")
        self.assertEqual(records[0]["codex_exit"], 0)
        self.assertEqual(records[0]["test_exit"], 1)

        self.assert_prompt_cleanup(run)


if __name__ == "__main__":
    unittest.main()
