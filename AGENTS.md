# AGENTS.md — codex-loop-starter

AI作業の入口。目的はPURPOSE.md、計画はORDER.md、受入はEVAL.mdを参照する。

- 共通運用の仕組みへの接続: 共通の配置・形式・profile・skill呼出契約は tas-repository-standard（`registry/standards.yaml`）が所有し、標準の維持と適用は `repository-standard-maintenance` skill に従う。本ファイルはその接続点であり、共通ルールは複製しない。接続は `tools/check_agents_wiring.py` で検証する。
