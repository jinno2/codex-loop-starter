# Goal

## 正本への参照

- 長期計画: [ORDER.md](../ORDER.md)
- 評価基準: [EVAL.md](../EVAL.md)
- 状態・マイルストーン: [docs/MILESTONES.md](MILESTONES.md)

## Active Goal

- **目標**: [MS-001](MILESTONES.md#ms-001-verify-the-one-command-success-path-locally) — `start.sh` のローカル成功パスと `try-loop/` 書き込み境界の検証
- **完了条件**: `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` で成功パスケースが収集・合格し、サンプル出力・`try-loop/results/log.jsonl`・実行前後のディレクトリ比較による書き込み境界が確認されること。
- **期限**: 次回の実装実行（目安 30 分）

## Next Action

1. `tests/test_start_retry.py` に、チェックイン済みの `run_loop.py` と `jobs/example-job.md` を返すスタブ `curl` および決定論的出力を行うスタブ `codex` を用いたテストを追加する。
2. `python3 -m unittest discover -s tests -p 'test_start_retry.py' -v` を実行し、出力・JSONL 記録・一時ワークスペースの前後差分を `docs/MILESTONES.md` の MS-001 Evidence に記録する。
