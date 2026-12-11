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

Milestone Work: [MS-001-W1](MILESTONES.md#work-ms-001-w1)
