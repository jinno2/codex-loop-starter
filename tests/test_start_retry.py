import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


START_SH = Path(__file__).resolve().parents[1] / "start.sh"
REPOSITORY = START_SH.parent

# The success-path fixture runs the real launcher and real Python inside a
# temporary workspace. Instrumentation of the outer test runner must not leak
# into that workspace, or the inner `python3 -m unittest` run would report to
# the outer runner instead of only to the workspace's own result log.
ISOLATED_ENV_KEYS = (
    "AIHUB_TEST_REPORT_DIR",
    "PYTEST_ADDOPTS",
    "PYTHONHOME",
    "PYTHONPATH",
    "PYTHONSTARTUP",
)


class StartRetryTests(unittest.TestCase):
    def run_start(self, outcomes):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            bindir = root / "bin"
            bindir.mkdir()
            count = root / "python-count"
            outcomes_file = root / "outcomes"
            outcomes_file.write_text(" ".join(map(str, outcomes)))

            codex = bindir / "codex"
            codex.write_text("#!/bin/sh\nexit 0\n")
            curl = bindir / "curl"
            curl.write_text('#!/bin/sh\nwhile [ "$#" -gt 0 ]; do\n'
                            '  if [ "$1" = "-o" ]; then shift; : > "$1"; exit 0; fi\n'
                            '  shift\ndone\nexit 1\n')
            python = bindir / "python3"
            python.write_text(
                '#!/bin/sh\n'
                f'count_file={str(count)!r}\n'
                f'outcomes_file={str(outcomes_file)!r}\n'
                'n=0; [ ! -f "$count_file" ] || n=$(cat "$count_file")\n'
                'n=$((n + 1)); echo "$n" > "$count_file"\n'
                'set -- $(cat "$outcomes_file")\n'
                'i=1; while [ "$i" -lt "$n" ]; do shift; i=$((i + 1)); done\n'
                'exit "${1:-1}"\n'
            )
            for command in (codex, curl, python):
                command.chmod(0o755)

            env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}")
            result = subprocess.run(
                ["bash", str(START_SH)], cwd=root, env=env,
                text=True, capture_output=True, check=False,
            )
            calls = int(count.read_text()) if count.exists() else 0
            return result, calls

    def test_retries_once_and_succeeds(self):
        result, calls = self.run_start([1, 0])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(calls, 2)
        self.assertIn("=== 完了! ===", result.stdout)

    def test_stops_after_two_failures(self):
        result, calls = self.run_start([1, 1])
        self.assertEqual(result.returncode, 1)
        self.assertEqual(calls, 2)
        self.assertIn("2回とも失敗しました", result.stdout)

    def test_real_start_success_path_uses_try_loop_only(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            workspace = root / "workspace"
            workspace.mkdir()
            bindir = root / "bin"
            bindir.mkdir()

            python = bindir / "python3"
            python.write_text(f'#!/bin/sh\nexec {sys.executable!r} "$@"\n')
            curl = bindir / "curl"
            curl.write_text(
                "#!/bin/sh\n"
                "set -eu\n"
                "url=\n"
                "output=\n"
                "while [ \"$#\" -gt 0 ]; do\n"
                "  case \"$1\" in\n"
                "    -o) shift; output=$1 ;;\n"
                "    http://*|https://*) url=$1 ;;\n"
                "  esac\n"
                "  shift\n"
                "done\n"
                "case \"$url\" in\n"
                f"  */run_loop.py) cat {str(REPOSITORY / 'run_loop.py')!r}"
                " > \"$output\" ;;\n"
                f"  */jobs/example-job.md) cat"
                f" {str(REPOSITORY / 'jobs' / 'example-job.md')!r}"
                " > \"$output\" ;;\n"
                "  *) echo \"unexpected curl URL: $url\" >&2; exit 1 ;;\n"
                "esac\n"
            )
            codex = bindir / "codex"
            codex.write_text(
                "#!/bin/sh\n"
                "set -eu\n"
                "eval \"prompt=\\${$#}\"\n"
                "case \"$prompt\" in\n"
                "  *counter.py*) ;;\n"
                "  *) echo \"codex did not receive the sample job\" >&2; exit 1 ;;\n"
                "esac\n"
                "cat > counter.py <<'PY'\n"
                "from pathlib import Path\n"
                "\n"
                "\n"
                "def count(path):\n"
                "    data = Path(path).read_bytes()\n"
                "    text = data.decode('utf-8')\n"
                "    return {\n"
                "        'lines': len(text.splitlines()),\n"
                "        'words': len(text.split()),\n"
                "        'bytes': len(data),\n"
                "    }\n"
                "PY\n"
                "cat > test_counter.py <<'PY'\n"
                "import tempfile\n"
                "import unittest\n"
                "from pathlib import Path\n"
                "\n"
                "from counter import count\n"
                "\n"
                "\n"
                "class CounterTests(unittest.TestCase):\n"
                "    def test_empty_file(self):\n"
                "        with tempfile.TemporaryDirectory() as temp:\n"
                "            path = Path(temp) / 'empty.txt'\n"
                "            path.write_bytes(b'')\n"
                "            self.assertEqual(\n"
                "                count(path),\n"
                "                {'lines': 0, 'words': 0, 'bytes': 0},\n"
                "            )\n"
                "\n"
                "    def test_missing_file(self):\n"
                "        with tempfile.TemporaryDirectory() as temp:\n"
                "            with self.assertRaises(FileNotFoundError):\n"
                "                count(Path(temp) / 'missing.txt')\n"
                "PY\n"
            )
            for command in (python, curl, codex):
                command.chmod(0o755)

            env = {
                key: value
                for key, value in os.environ.items()
                if key not in ISOLATED_ENV_KEYS
            }
            env["PATH"] = f"{bindir}{os.pathsep}{os.environ['PATH']}"

            def listing():
                return {
                    path.relative_to(workspace).as_posix()
                    for path in workspace.rglob("*")
                }

            before = listing()
            result = subprocess.run(
                ["bash", str(START_SH)], cwd=workspace, env=env,
                text=True, capture_output=True, check=False,
            )

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("=== 完了! ===", result.stdout)

            try_loop = workspace / "try-loop"
            self.assertTrue((try_loop / "counter.py").is_file())
            self.assertTrue((try_loop / "test_counter.py").is_file())
            self.assertEqual(
                (try_loop / "run_loop.py").read_bytes(),
                (REPOSITORY / "run_loop.py").read_bytes(),
            )
            self.assertEqual(
                (try_loop / "jobs" / "example-job.md").read_bytes(),
                (REPOSITORY / "jobs" / "example-job.md").read_bytes(),
            )

            records = (try_loop / "results" / "log.jsonl").read_text(
                encoding="utf-8"
            ).splitlines()
            self.assertEqual(len(records), 1)
            record = json.loads(records[0])
            self.assertEqual(record["job"], "example-job.md")
            self.assertEqual(record["codex_exit"], 0)
            self.assertEqual(record["test_exit"], 0)
            self.assertEqual(record["status"], "green")

            added_outside = {
                path
                for path in listing() - before
                if path != "try-loop" and not path.startswith("try-loop/")
            }
            self.assertEqual(added_outside, set())


if __name__ == "__main__":
    unittest.main()
