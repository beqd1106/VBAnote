# l-rs3 修正記録

- 修正した指摘：28件（採点結果の問題IDごとに1件として集計。B・D併記も1件）
- 直さなかった指摘：0件。全指摘を確認し、修正しました。
- ヒント：b-rs3-01、03〜09、11、14、15、d-rs3-06〜08は、答えや誤りの箇所を直接示さず、比較の軸を示す表現に変更しました。
- 選択肢：b-rs3-12、q-rs3-01〜04、07、08、10〜12、15、d-rs3-01、02、06、09は、関連する選択肢の具体性をそろえ、×の理由も更新しました。d-rs3-01は空き容量不足の事実、d-rs3-02は取得側の権限と複製に関する条件を問題文に補いました。
- 公式資料との照合で、ECSのスケーリング方式が3方式に限られるように読めるカード表現も修正しました。参照：[ECSの自動スケーリング](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-auto-scaling.html)、[ECSのIAMロール](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-iam-role-overview.html)。
- 検証：`python -I design/new_exams/saa/check.py l-rs3` 相当をインストール済みPythonの絶対パスで実行し、OK。正解位置は各10問。
