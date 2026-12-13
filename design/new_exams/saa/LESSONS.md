# SAA-C03 レッスン一覧と担当範囲（2026-12-13 案）
領域ID：secure＝セキュアな設計（30%）／resilient＝弾力性（26%）／performance＝高性能（24%）／cost＝コスト最適化（20%）
既存の CLF（aws）教材は「サービスが何か」。SAA は**要件から設計を選ぶ**試験なので、確認・ドリルの問題は「会社の状況と要件（2〜4文）→最も適切な設計」を中心にする。
「扱わない」は他レッスンの担当。触れるのは1文まで、問題にしない。

| ID | 領域 | タイトル案 | 扱う | 扱わない（担当） |
|---|---|---|---|---|
| l-sc1 | secure | IAMの設計 | ルートユーザーの保護とMFA、IAMユーザー・グループ・ロール・ポリシー、アイデンティティベースとリソースベースのポリシー、ポリシーの評価（明示的な拒否が優先）、最小特権、EC2やLambdaにロールを付ける（アクセスキーを埋め込まない）、権限の境界は考え方だけ | 複数アカウント（sc2） |
| l-sc2 | secure | 複数アカウントとフェデレーション | AWS Organizations、SCP（許可を与えない・上限を決める）、AWS Control Tower、IAM Identity Center、STS・ロールの切り替え・クロスアカウントアクセス、外部ID、Directory Service と SAML フェデレーション、Cognito（アプリ利用者のサインイン）との違い、AWS RAM | 一括請求の費用面（co1） |
| l-sc3 | secure | VPCのセキュリティ設計 | パブリック/プライベートサブネット、ルートテーブル、インターネットゲートウェイ、NATゲートウェイ（プライベートから外への通信）、セキュリティグループ（ステートフル・許可のみ）とネットワークACL（ステートレス・拒否も可・番号順）、踏み台とSystems Manager Session Manager、VPCエンドポイント（ゲートウェイ型・インターフェイス型）、VPCフローログ | VPC間・オンプレ接続（pf5）、NATの費用（co4） |
| l-sc4 | secure | アプリを守るサービス | AWS WAF（SQLインジェクション・XSS・レート制限）、AWS Shield Standard/Advanced、Firewall Manager、Network Firewall、Secrets Manager（自動ローテーション）と Systems Manager Parameter Store の違い、GuardDuty・Macie・Inspector・Security Hub・Detective の使い分け、Cognito のユーザープールとIDプール | KMS（sc5） |
| l-sc5 | secure | データの暗号化と保護 | KMS（AWSマネージドキー・カスタマーマネージドキー・キーポリシー・自動ローテーション）、CloudHSM との違い、S3 の暗号化（SSE-S3・SSE-KMS・SSE-C・クライアント側）、EBS・RDSの暗号化（作成時・スナップショット経由）、ACM と TLS、S3 のバージョニング・Object Lock・MFA Delete、S3のアクセス管理（バケットポリシー・ブロックパブリックアクセス・署名付きURL）、AWS Backup | ストレージクラス（co2） |
| l-rs1 | resilient | 疎結合とメッセージング | SQS（標準とFIFO・可視性タイムアウト・デッドレターキュー・ロングポーリング）、SNS（pub/sub・ファンアウト）、EventBridge（イベントのルール・スケジュール）、Amazon MQ（既存プロトコルの移行）、キューでピークをならす設計 | Kinesis（pf6） |
| l-rs2 | resilient | サーバーレスとAPI | Lambda（イベント駆動・同時実行・タイムアウトの考え方・VPC内実行）、API Gateway（REST/HTTP/WebSocket・スロットリング・キャッシュ・認可）、Step Functions（ワークフロー・エラー処理）、Fargate との違い、ステートレス設計とセッションの外出し | Lambdaの性能設定（pf2） |
| l-rs3 | resilient | コンテナ | コンテナへの移行の判断、ECS と EKS、起動タイプ（EC2 と Fargate）、ECR、ECS Anywhere・EKS Anywhere、タスクロール、サービスのスケーリング | — |
| l-rs4 | resilient | 負荷分散とAuto Scaling | ELB（ALB：L7・パス/ホストでの振り分け、NLB：L4・固定IP・超低遅延、GWLB：仮想アプライアンス）、ヘルスチェック、クロスゾーン、スティッキーセッション、EC2 Auto Scaling（起動テンプレート・ターゲット追跡・スケジュール・予測）、水平/垂直スケール、複数AZへの分散 | 負荷分散の費用比較（co3） |
| l-rs5 | resilient | 高可用性と災害対策 | マルチAZとマルチリージョン、単一障害点の排除、DR戦略4つ（バックアップと復元・パイロットライト・ウォームスタンバイ・マルチサイト/アクティブ-アクティブ）とRPO/RTO・費用の関係、Route 53（ルーティングポリシー：シンプル・加重・レイテンシー・フェイルオーバー・位置情報・地理的近接性・複数値回答、ヘルスチェック）、Service Quotas（スタンバイ環境のクォータ） | — |
| l-rs6 | resilient | データベースとデータの耐久性 | RDS マルチAZ（スタンバイは読めない）とリードレプリカ（読み取り拡張・非同期・リージョン間）、Aurora（クラスターボリューム・レプリカ・Aurora Global Database）、RDS Proxy、DynamoDB グローバルテーブル・ポイントインタイムリカバリ、S3 のレプリケーション（同一/クロスリージョン）、EBS スナップショット、AWS Backup によるバックアップ計画 | DBの選択・性能（pf3） |
| l-rs7 | resilient | 自動化と運用の見える化 | CloudFormation（IaC・イミュータブルインフラ・スタック）、Elastic Beanstalk、Systems Manager（Patch Manager・Run Command・Parameter Store は名前だけ）、CloudWatch（メトリクス・アラーム・ログ）、CloudTrail（APIの記録）、AWS Config（設定の記録と準拠）、X-Ray（分散トレース）、レガシーアプリを変えずに信頼性を上げる方法 | — |
| l-pf1 | performance | ストレージの選択 | オブジェクト・ファイル・ブロックの違い、S3（性能・マルチパートアップロード・Transfer Acceleration）、EBS（gp3・io2・st1・sc1 の使い分け、1つのAZ）、インスタンスストア（一時的）、EFS（複数のEC2から共有・Linux）、FSx（Windows File Server・Lustre・NetApp ONTAP・OpenZFS の使い分け）、Storage Gateway（ファイル・ボリューム・テープ） | ストレージクラスと費用（co2） |
| l-pf2 | performance | コンピューティングの性能 | EC2 インスタンスファミリー（汎用・コンピューティング最適化・メモリ最適化・ストレージ最適化・高速コンピューティング）、プレイスメントグループ（クラスター・パーティション・分散）、拡張ネットワーキング、AWS Batch、Amazon EMR、Lambda のメモリとCPU、Outposts・Wavelength・Local Zones の考え方 | 購入オプション（co3） |
| l-pf3 | performance | データベースの選択と性能 | リレーショナルと非リレーショナル、RDS（エンジンの選択・Provisioned IOPS）、Aurora と Aurora Serverless、DynamoDB（パーティションキー・オンデマンド/プロビジョンド・DAX）、ElastiCache（Redis OSS/Valkey と Memcached、キャッシュ戦略：遅延読み込み・書き込みスルー）、Redshift（列指向・分析）、DocumentDB・Neptune・Keyspaces・Timestream の用途、DMS と Schema Conversion（同種/異種移行） | 耐久性（rs6）、費用（co4） |
| l-pf4 | performance | エッジとグローバル配信 | CloudFront（キャッシュ・オリジン・OAC・署名付きURL/Cookie・地理的制限）、Global Accelerator（エニーキャストIP・TCP/UDP・リージョン間のフェイルオーバー）、CloudFront と Global Accelerator の使い分け、S3 Transfer Acceleration との違い、Lambda@Edge・CloudFront Functions の考え方 | — |
| l-pf5 | performance | ネットワークの構成と接続 | CIDRとサブネットの設計（重複させない）、VPCピアリング（推移的でない）、Transit Gateway（ハブ）、PrivateLink（サービスを公開する側と使う側）、Site-to-Site VPN・Client VPN・Direct Connect（専用線・暗号化は別途・VPNとの併用）、Direct Connect Gateway、Route 53 Resolver（ハイブリッドDNS） | VPCのセキュリティ（sc3） |
| l-pf6 | performance | データの取り込みと分析 | Kinesis Data Streams・Amazon Data Firehose・Kinesis Video Streams、Amazon MSK、Glue（ETL・Data Catalog・クローラー）、Athena（S3をSQLで）、Lake Formation（データレイクの権限）、EMR、Amazon Quick（可視化）、OpenSearch Service、データ形式（CSV→Parquet）、DataSync・Transfer Family・Snow Family（大量データの移送） | — |
| l-co1 | cost | コストの見える化と管理 | Cost Explorer、Budgets、Cost and Usage Report、コスト配分タグ、Organizations の一括請求（ボリューム割引の合算）、Compute Optimizer、Trusted Advisor のコスト項目、本番と非本番で求める可用性を分ける考え方 | 各サービスの割引（co2〜co4） |
| l-co2 | cost | ストレージのコスト最適化 | S3 ストレージクラス（標準・Intelligent-Tiering・標準IA・1ゾーンIA・Glacier Instant Retrieval・Glacier Flexible Retrieval・Glacier Deep Archive）、ライフサイクルルール、リクエスタ支払い、EBS（gp2→gp3・不要なスナップショット）、EFS の低頻度アクセス、データ転送の最も安い方法（オンライン・DataSync・Snow） | 暗号化（sc5） |
| l-co3 | cost | コンピューティングのコスト最適化 | オンデマンド・リザーブドインスタンス・Savings Plans（Compute/EC2 Instance）・スポットインスタンス（中断されてよい処理）、適切なサイズ、Graviton、Auto Scaling で台数を合わせる、ハイバネーション、Lambda・Fargate・EC2 の費用の考え方、ALB・NLB・GWLB の選択 | — |
| l-co4 | cost | データベースとネットワークのコスト最適化 | DynamoDB オンデマンドとプロビジョンド（Auto Scaling）、Aurora Serverless、リードレプリカとキャッシュで大きいインスタンスを避ける、スナップショットの保持、データ転送料金の考え方（受信・送信・AZ間・リージョン間）、NATゲートウェイの数と費用、VPCゲートウェイエンドポイント（S3・DynamoDB）で NAT を通さない、CloudFront で転送費を抑える、Direct Connect と VPN の費用 | — |
| l-cs1 | resilient | 総まとめ：要件から設計を選ぶ | 全範囲をまたぐ場面判断。問題ごとに domain は本来の領域（secure/resilient/performance/cost）を付ける。本文は「要件の言葉→設計」の判断表（「最も運用負荷が少ない」「最も費用対効果が高い」「最小限の変更で」などの決め手の読み方）中心 | 新しい知識は増やさない |
