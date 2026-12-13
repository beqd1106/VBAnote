本文だけで解けた: 40/40

l-sc3 | C | NATゲートウェイは単一AZだけと断定している | ゾーン型と、複数AZに対応する[リージョン型](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html)を区別する

l-sc3 | C | Session ManagerにはEC2のインスタンスプロファイルが必須と断定している | [デフォルトホスト管理設定](https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-instance-permissions.html)でも権限を付与できると補足する

l-sc3 | C | AWSサービスへのNAT経由通信が必ずインターネットを通るとしている | IGWを通るが[AWSネットワーク内にとどまる](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html)経路もあると明記する

q-sc3-11 | C | 指定エンドポイントだけでは接続元をプライベートサブネットに限定できない | [VpcSourceIp条件](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)も併用するか、設問の要件をエンドポイント限定にする

q-sc3-13 | C | 全IP通信の記録を求めるが、フローログには[記録対象外や欠落](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-limitations.html)がある | 対象となる通信の記録に要件を改め、記録欠落の可能性を解説する