# l-rs6 修正結果

指摘 29 件を修正。修正しなかった指摘は 0 件。

採点の修正案のうち、Multi-AZ DB クラスターを自動フェイルオーバーの誤答にする案は採用せず、シングルAZ構成などに変更しました。クラスターも自動切り替えに対応するためです。AWS Backup プランはバックアップの計画と復元元の保存データを区別して説明しました。既存オブジェクトの複製は、設定後に更新されたオブジェクトまで除外する断定を避けました。

確認した AWS 公式資料：
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html
- https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-ebs.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-batch-replication-new-config.html
