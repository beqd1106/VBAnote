# AWS Certified Solutions Architect – Associate（SAA-C03）公式の出題範囲（2026-12-13 取得）
出典：https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html （各領域のページ・対象サービス・対象外サービス）。PDF の日付は 2026-12-12。後継（SAA-C04）の発表は確認できず。
形式：採点対象50問＋採点されない15問（どれかは分からない）。択一（4つから1つ）と複数選択（5つ以上から2つ以上）。100〜1,000点、合格720点。補償型（領域ごとの合格は不要）。未回答は不正解・推測の減点なし。対象：AWSで設計の実務経験1年程度。

## 第1分野 セキュアなアーキテクチャの設計（30%）
1.1 AWSリソースへの安全なアクセス：複数アカウントのアクセス管理、IAM・IAM Identity Center によるフェデレーション、AZ・リージョン、最小特権、責任共有モデル／ルートユーザーとIAMユーザーへのMFA、ユーザー・グループ・ロール・ポリシーの認可モデル、STS・ロールの切り替え・クロスアカウント、Control Tower・SCP、リソースポリシーの使いどころ、ディレクトリサービスとIAMロールのフェデレーション
1.2 安全なワークロード：設定と認証情報の保護、サービスエンドポイント、ポート・プロトコル・通信の制御、Cognito・GuardDuty・Macie、DDoS・SQLインジェクション／セキュリティグループ・ルートテーブル・ネットワークACL・NATゲートウェイを含むVPC設計、パブリック/プライベートサブネットの分割、Shield・WAF・IAM Identity Center・Secrets Manager、VPN・Direct Connect による外部接続の保護
1.3 データのセキュリティ：データのアクセスとガバナンス、復旧、保持と分類、暗号化と鍵管理／コンプライアンス要件、保存時の暗号化（KMS）、転送時の暗号化（ACM・TLS）、鍵のアクセスポリシー、バックアップと複製、データのアクセス・ライフサイクル・保護のポリシー、鍵のローテーションと証明書の更新

## 第2分野 弾力性に優れたアーキテクチャの設計（26%）
2.1 スケーラブルで疎結合：API Gateway、Transfer Family・SQS・Secrets Manager、キャッシュ戦略、マイクロサービス（ステートレス/ステートフル）、イベント駆動、水平/垂直スケール、CDN、コンテナへの移行、ALB、多層アーキテクチャ、pub/sub、Fargate・Lambda、オブジェクト/ファイル/ブロック、ECS・EKS、リードレプリカ、Step Functions
2.2 高可用性・耐障害性：AZ・リージョン・Route 53、Comprehend・Polly などのマネージドサービス、ルートテーブル、DR戦略（バックアップと復元・パイロットライト・ウォームスタンバイ・アクティブ/アクティブ、RPO・RTO）、分散設計、フェイルオーバー、イミュータブルインフラ、ALB、RDS Proxy、Service Quotas とスロットリング、耐久性と複製、X-Ray／整合性を保つ自動化、単一障害点の排除、データの耐久性と可用性、要件に合うDR戦略、アプリを変更できないレガシーの信頼性向上

## 第3分野 高性能なアーキテクチャの設計（24%）
3.1 ストレージ：ハイブリッドストレージ、S3・EFS・EBS、オブジェクト/ファイル/ブロック／性能要件と将来の拡張に合うストレージ
3.2 コンピューティング：Batch・EMR・Fargate、エッジ、pub/sub、EC2 Auto Scaling・AWS Auto Scaling、Lambda・Fargate、ECS・EKS／独立してスケールできる分離、スケーリングの指標と条件、EC2インスタンスタイプ、Lambdaのメモリなどのサイズ
3.3 データベース：ElastiCache、読み取り中心/書き込み中心、キャパシティ（キャパシティユニット・インスタンスタイプ・Provisioned IOPS）、接続とプロキシ、同種/異種移行、リードレプリカ、サーバーレス・リレーショナル/非リレーショナル・インメモリ／Aurora・DynamoDB の選択、MySQL と PostgreSQL、キャッシュの組み込み
3.4 ネットワーク：CloudFront・Global Accelerator、サブネット階層・ルーティング・IPアドレス設計、ALB、VPN・Direct Connect・PrivateLink／グローバル・ハイブリッド・多層のトポロジー、将来の拡張、リソースの配置、負荷分散の選択
3.5 データの取り込みと変換：Athena・Lake Formation・Amazon Quick、取り込みの頻度、DataSync・Storage Gateway、Glue、取り込み口の保護、サイズと速度、Kinesis／データレイクの構築と保護、ストリーミング、転送、可視化、EMR、CSV→Parquet の変換

## 第4分野 コストを最適化したアーキテクチャの設計（20%）
4.1 ストレージ：リクエスタ支払い、コスト配分タグ・複数アカウントの一括請求、Cost Explorer・Budgets・Cost and Usage Report、FSx・EFS・S3・EBS、バックアップ、HDD/SSD のボリュームタイプ、ライフサイクル、DataSync・Transfer Family・Storage Gateway、アクセスパターン、階層化／一括アップロード、容量の見積もり、最も安い転送方法、ストレージの自動拡張、S3ライフサイクル、バックアップ・アーカイブ、移行サービス、ストレージ層、最も費用対効果の高いサービス
4.2 コンピューティング：購入オプション（スポット・リザーブド・Savings Plans）、エッジ処理、Outposts、インスタンスファミリーとサイズ、コンテナ・サーバーレス、Auto Scaling・ハイバネーション／ALB（L7）・NLB（L4）・Gateway Load Balancer、水平/垂直、Lambda・EC2・Fargate、本番と非本番の可用性の違い
4.3 データベース：キャッシュ、保持ポリシー、キャパシティユニット、接続とプロキシ、同種/異種移行、リードレプリカ、Aurora・DynamoDB／スナップショット頻度、DynamoDB と RDS・サーバーレス、時系列・列指向、スキーマとデータの移行
4.4 ネットワーク：NATインスタンスとNATゲートウェイ、専用線・VPN、Transit Gateway・VPCピアリング、DNS／NATゲートウェイを共有1つかAZごとか、Direct Connect と VPN とインターネット、転送料金を抑える経路（リージョン間・AZ間・プライベート→パブリック・Global Accelerator・VPCエンドポイント）、CDN、スロットリング、帯域の割り当て

## 対象外（問題にしない）
Amazon MWAA、Lightsail、RDS on VMware、CDK・CloudShell・CodeArtifact・CodeBuild・CodeCommit・CodeDeploy・Corretto・Fault Injection Service・SDK、Location Service、GameLift、IoT 全般、深層学習のAMI・コンテナ・フレームワーク、HealthLake、Inferentia、Personalize、コンソールのモバイルアプリ、Distro for OpenTelemetry、Elemental 各種・IVS、Migration Evaluator、Cloud Map、Braket、Ground Station
