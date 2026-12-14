# l-sc3 修正記録（第2回）

直した指摘: 5件。直さなかった指摘: 0件。

- NATゲートウェイのAZ構成（`l-sc3`）：本文・カード・`b-sc3-05`・`q-sc3-03`・`d-sc3-04`で、1つのAZに配置する既定のゾーン型と、複数AZに自動で広がるリージョン型を区別する表現に統一。
- Session Managerの権限付与（`l-sc3`）：本文・カード・`b-sc3-11`・`q-sc3-08`・`d-sc3-09`で、インスタンスプロファイルへのIAMロール関連付けに加え、デフォルトホスト管理設定でも権限付与できる旨を補足。
- NAT経由のAWSサービス通信経路（`l-sc3`）：本文・カード・用語集・`q-sc3-09`・`q-sc3-10`・`d-sc3-05`・`d-sc3-08`で、IGWを通るがAWSネットワーク内にとどまる経路もある旨を明記し、IGWやNATを使わないプライベート接続要件へ表現を統一。
- S3バケットのアクセス元限定（`q-sc3-11`）：設問の要件を特定経路（VPCエンドポイント）経由への限定に改め、「確実に」の断定を削除。本文・カード・解説で、特定サブネットのIP範囲まで絞る場合は`aws:VpcSourceIp`条件を併用する旨を補足。
- VPCフローログの記録対象と欠落（`q-sc3-13`）：設問を記録対象のIP通信の履歴保管へ改め、本文・カード・解説に対象外通信とAWS内部制約・エラーによる記録欠落（SKIPPED）の可能性を追記。

確認したAWS公式資料：[Regional NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html)、[Default Host Management Configuration](https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-instance-permissions.html)、[Access an AWS service using an interface VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html)、[Access S3 using VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)、[Flow log limitations](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-limitations.html)。
