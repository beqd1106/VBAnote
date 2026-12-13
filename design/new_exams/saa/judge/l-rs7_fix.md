# l-rs7 修正記録

- 修正した指摘：38件（採点結果の問題IDごとの指摘行を1件として集計）
- 直さなかった指摘：0件
- 問題数・問題ID・正解位置は維持。

誤答理由を各問題の要件に合わせ、選択肢の表現とヒントの答え漏れを修正した。採点案はそのまま採用せず、たとえばドリフトを考慮する変更セットも存在するため、設定差分を問う問題では変更セットを誤答にせずスタックイベントに差し替えた。

確認資料：AWS 公式 [ドリフトを考慮した変更セット](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/drift-aware-change-sets.html)、[ドリフト検出](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html)、[変更セット](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html)。
