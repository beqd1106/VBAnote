# l-pf6 修正記録

修正した指摘：5件。直さなかった指摘：0件。

- b-pf6-01、q-pf6-02、d-pf6-03：Amazon MSKでも独立した読み取りと再処理が可能なため、Kafka クラスターを使わない条件を追加し、解説と誤答理由、本文とカードの関連記述を整合させた。
- q-pf6-11：問題文に合わせ、解説の決め手を Spark から Hadoop に修正した。
- d-pf6-07：変換元の CSV が選択肢にあることで消去できてしまうため、集計用に保存する形式を問う文に修正した。

確認資料：[Amazon MSK Serverless の公式ドキュメント](https://docs.aws.amazon.com/msk/latest/developerguide/serverless.html)。クラスター容量の管理を避けるという条件だけでは区別しない。
