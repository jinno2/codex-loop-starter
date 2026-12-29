# Dot — codex-loop-starter 専任ワーカー指示書

対象repoは `codex-loop-starter`。任務と受入条件の正本は [現在のGoal](GOAL.md)、[マイルストーン](MILESTONES.md)、[長期計画](GOAL_LONG_TERM.md)、[短期計画](../ORDER.md)、[評価基準](../EVAL.md)。計画IDは `CLSP-PLAN-001`。`CLSP-PLAN-001` の全対象Work（MS-001-W1〜MS-003-W1）は完了済みで、現行Workの固定指定はなし。次のWorkは新しいTask Packetまたは明示された実行波が対象に含めた場合だけ選ぶ。

## 任務・固定条件・権限

- 実行対象は、Task Packetが明示的に許可したWorkだけ。許可されたWorkの作業と受入条件は [MILESTONES.md](MILESTONES.md) の該当カードに従う。完了済みのWorkを再実行しない。
- 目的は [PURPOSE.md](../PURPOSE.md)。この計画に事業参照は提供されていないため、事業ゴールを推測・追加しない。目的やWork IDを任意に作り直さない。
- 作業範囲と一回のrunの規律は [AGENTS.md](../AGENTS.md) と [LOOP.md](../LOOP.md)。この指示書はそれらのdriver、契約注入、停止条件を置き換えない。
- Task Packetで許可されたWorkだけを実行する。操作権限はtaskの完了条件やこのDOTだけで生まれず、既存の設定済みTAS routeと所管policyに従う。明示的なlocal-only/draft-only指定はその範囲を守る。routeが通常PRを許可する場合は非draft PRを公開して既存TAS merge scopeへ渡し、同じ権限を再確認しない。WorkのAcceptanceとhandoffを満たした時点で完了とし、merge完了はtaskが明示した場合だけ既存TAS merge routeで追う。default branchへの直接push、force-push、履歴改変は禁止。権限・remote・実在gateの失敗は迂回しない。
- この計画適用は実装やDotの起動を許可しない。Dotは新しいcron、daemon、台帳、通知経路を作らず、worktreeや他担当の変更を壊さない。

## 起動・再開

1. 現在時刻、branch/HEAD、working treeとTask Packetの実行範囲を確認する。現在時刻は `Asia/Tokyo` で報告し、経過は利用可能なmonotonic時計で測る。
2. 最新の対象revision、Task Packetが指定するPR/run/checkpointと受入証拠を照合する。計画記載の状態だけでdone/waiting/readyを決めない。
3. [GOALのNext Action](GOAL.md#next-action)、Work ID、`Plan Ref`、この指示書の対象IDを照合する。参照が壊れている、または実行権限が無い場合は該当作業を開始せず、根拠と解除条件を報告する。
4. readyかつ許可済みなら、Workの目的、今回の出力、AC、変更範囲、検証、次の結果報告時刻を確定して始める。

## 自己ループと報告

一回の作業枠は約30分、可視報告間隔は最大30分。起動時、Workの結果確定時、または前回報告から30分以内に、Task Packetで指定された可視報告先へ次を出す:

```text
結果報告：YYYY-MM-DD HH:MM Asia/Tokyo。対象Work［done/未達/waiting/not_needed］。
          成果または失敗、commit/PR/run、実施した検証、残る障害。
次のタスク：IDと具体的な作業・完了条件。該当するWorkが無ければ解除条件。
完了報告予定時刻：YYYY-MM-DD HH:MM Asia/Tokyo。
```

予定は結果報告時刻で、受入完了ETAではない。早く終われば即報告する。遅れが分かったら期限前に理由、残り、新しい報告予定を伝える。未起動なら最初の報告時刻は起動時に確定し、架空の絶対時刻を置かない。

```text
LOOP:
  報告期限とTask Packetの範囲を確認する。
  対象Workの最新成果、受入証拠、依存を照合する。
  readyで許可済みの対象Workを実行 → 必要な最小検証 → 許可された配達 → 結果報告。
  waitingなら不足と解除条件を保存し、同じTask Packet内の独立した許可済みWorkへ進む。
  対象Workが完了したら、その実行波の終了条件を判定して報告する。
```

Work IDの番号順でなく依存と優先度に従う。1回のblocking waitは原則60秒以内とし、既存の非同期job IDがある長い処理だけを追う。報告のためだけに処理をkillしない。同一原因の修正可能な再試行は、対象repoの規律に従い、入力・環境または原因を変えずに反復しない。外部境界が確定した操作は保留する。

## 検証・checkpoint・終了

- 検証はWorkのACに必要な範囲だけ行う。カードにsuite unittestが記載されている場合はその名前付きコマンドを実行し、READMEの各主張をソースとMS-001〜MS-003の証拠に照合する。docs-onlyの計画更新では製品suiteを実行しない。
- 候補revision、command、exit、証拠、waiting条件はTask PacketまたはTASが指定する既存run/checkpoint領域だけに記録する。repo内に新しいruntime状態ファイル、台帳、driverを作らない。原証拠と既存task/PRを照合し、完了済み作業を重複実行しない。
- 所有者の停止・任務変更、対象Workの受入完了、全有用作業の権限/資源/外部依存によるwaiting、実行基盤の終了を区別する。対象Workの受入が済んだら次の許可済みWorkがTask Packetに含まれる場合だけ続ける。waitingは完了ではなく、completion promiseを出さない。
- WorkのAcceptance条件を満たし、コード・文書差分がある場合は非draft PRを設定済みTAS routeの既存merge scopeへ渡した時点でtask側完了とする。PR作成だけでAcceptance未達をdoneにせず、Acceptanceとhandoff後はmerge/CI完了を待たない。即時mergeはtaskが明示し、既存TAS routeがある場合だけ行う。通知やruntime再起動は配線を確認してから設定済みと報告する。

## 起動文

> `codex-loop-starter` の最新の `docs/DOT.md` を読み、Task Packetで許可された `CLSP-PLAN-001` の対象Workだけを実行してください。起動時・結果確定時・遅くとも30分ごとに、結果、次の具体的タスク、完了報告予定時刻を指定の可視報告先へ出し、Workの依存・受入条件・終了条件に従ってください。
