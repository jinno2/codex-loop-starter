# AGENTS.md — codex-loop-starter

AI作業の入口。目的は [PURPOSE.md](PURPOSE.md)、現在の目標は [docs/GOAL.md](docs/GOAL.md)、Workと受入条件は [docs/MILESTONES.md](docs/MILESTONES.md) と [EVAL.md](EVAL.md)、計画は [ORDER.md](ORDER.md)、実行手順は [docs/DOT.md](docs/DOT.md) と [LOOP.md](LOOP.md) を参照する。

- 共通運用の仕組みへの接続: 共通の配置・形式・profile・skill呼出契約は tas-repository-standard（`registry/standards.yaml`）が所有し、標準の維持と適用は `repository-standard-maintenance` skill に従う。本ファイルはその接続点であり、共通ルールは複製しない。接続検証はskill同梱のcheckerをsource位置から実行し、対象repoへコピーしない。
