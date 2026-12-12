# AZ-900 レッスン一覧と担当範囲（2026-12-13 確定・Codex/Agy相談反映）
領域ID：cloud＝クラウドの概念（25–30%）／arch＝Azureのアーキテクチャとサービス（35–40%）／mgmt＝Azureの管理とガバナンス（30–35%）
「扱わない」は他レッスンの担当。そこへは1文で触れる程度にとどめ、問題は作らない。

| ID | 領域 | タイトル案 | 扱う | 扱わない（担当） |
|---|---|---|---|---|
| l-cc1 | cloud | クラウドとは・共同責任モデル | クラウドの定義、オンプレミスとの違い、共同責任モデル（IaaS/PaaS/SaaSで責任がどう移るか、顧客に常に残る責任＝データ・アカウント・アクセス管理）、CapExとOpEx、従量課金の考え方 | 各サービスモデルの詳細（cc4）、利点（cc3） |
| l-cc2 | cloud | クラウドモデルと料金の考え方 | パブリック・プライベート・ハイブリッド・マルチクラウドの特徴とユースケース、Azure Arcは名前だけ触れる、消費ベース（従量課金）と予約などの価格モデルの比較の考え方、サーバーレスでの課金の考え方は軽く | Arcの詳細（mg4）、具体的な割引制度の詳細（mg1） |
| l-cc3 | cloud | クラウドの利点 | 高可用性、スケーラビリティ（垂直・水平）、弾力性、信頼性、予測可能性（性能・コスト）、セキュリティとガバナンス、管理性（クラウドの管理・クラウドでの管理） | SLAの数値、具体的なAzureサービスの使い方 |
| l-cc4 | cloud | IaaS・PaaS・SaaSとサーバーレス | 3つのサービスモデルの定義と例、ユースケースの選び方、責任範囲の比較（cc1と矛盾させない）、サーバーレスの考え方（PaaSの一種・イベント駆動・サーバー管理不要） | Functions・App Serviceの詳細（ar4） |
| l-ar1 | arch | Azureの物理インフラ | データセンター、リージョン、可用性ゾーン（すべてのリージョンにあるとは限らない）、ゾーン冗長とゾーン指定の考え方、リージョンペア（すべてのリージョンにあるとは限らない）、ソブリンリージョン（Azure Government・21Vianetが運営する中国のAzure） | 可用性セット（ar3） |
| l-ar2 | arch | 管理の階層 | リソース、リソースグループ（ネスト不可・1リソースは1グループ・グループと別リージョンでもよい・グループ削除で中身も削除）、サブスクリプション（課金とアクセスの境界）、管理グループ（ネスト可）、階層と設定の継承 | RBACの詳細（ar9）、Policy・ロック（mg3）、タグ（mg2） |
| l-ar3 | arch | 仮想マシンと関連サービス | VM（IaaS・OS管理は利用者）、VMに必要なリソース（ディスク・NIC・仮想ネットワーク・パブリックIP等）、VM Scale Sets、可用性セット（障害ドメイン・更新ドメイン）、Azure Virtual Desktop | コンテナー・App Service・Functions（ar4）、ネットワークの詳細（ar5） |
| l-ar4 | arch | コンテナー・App Service・Functions | コンテナーとVMの比較、Azure Container Instances、Azure Container Apps、AKS（名前と位置づけ程度）、App Service（Webアプリ・API）、Azure Functions（サーバーレス・イベント駆動）、要件からホスティング先を選ぶ | VMの詳細（ar3） |
| l-ar5 | arch | 仮想ネットワークと接続 | 仮想ネットワーク、サブネット、ピアリング、Azure DNS、VPN Gateway（インターネット経由の暗号化トンネル）、ExpressRoute（プライベート接続・インターネットを通らない・既定で暗号化されるわけではない）、パブリックエンドポイントとプライベートエンドポイント | ストレージ（ar6） |
| l-ar6 | arch | ストレージの種類と冗長性 | ストレージアカウント（種類の考え方）、Blob・Files・Queue・Table・ディスク、冗長性（LRS・ZRS・GRS・GZRS・RA-GRS・RA-GZRS）、冗長性はバックアップの代わりではない | アクセス層・移行ツール（ar7） |
| l-ar7 | arch | アクセス層とデータの移動・移行 | Blobのアクセス層（ホット・クール・コールド・アーカイブ、アーカイブはオフラインで読むには再ハイドレートが必要、保存費とアクセス費の関係）、AzCopy、Azure Storage Explorer、Azure File Sync、Azure Migrate、Azure Data Box | 冗長性（ar6） |
| l-ar8 | arch | IDと認証 | 認証と認可の違い、Microsoft Entra ID（旧Azure AD）、Microsoft Entra Domain Services、SSO、MFA、パスワードレス（Windows Hello for Business・Microsoft Authenticator・FIDO2）、外部ID（B2B・B2Cの考え方）、条件付きアクセス | RBAC（ar9） |
| l-ar9 | arch | アクセス制御とセキュリティ | Azure RBAC（ロールの割り当て・スコープ・継承）、ゼロトラスト（明示的に検証・最小特権・侵害を想定）、多層防御（層の考え方）、Microsoft Defender for Cloud（旧Azure Security Center） | Entra ID（ar8）、Policy・ロック（mg3） |
| l-mg1 | mgmt | コストに影響する要因と見積もり | コストに影響する要因（リソースの種類・使用量・リージョン・データ転送（受信と送信）・サブスクリプションの種類・Marketplace）、コストを下げる手段（予約・Savings Plan・スポットVM・Azure Hybrid Benefit・不要リソースの停止）、料金計算ツール（TCO計算ツールの扱いは「現在は料金計算ツールと移行の評価で見積もる」程度に慎重に） | Cost Management・タグ（mg2） |
| l-mg2 | mgmt | Cost Managementとタグ | Microsoft Cost Management（コスト分析・予算・アラート・推奨）、予算とアラートは自動で止めるものではない、タグ（名前と値・用途・継承されない・Policyで強制） | Policyの詳細（mg3） |
| l-mg3 | mgmt | ガバナンスとコンプライアンス | Microsoft Purview（データの把握・分類・ガバナンス）、Azure Policy（ルールの評価と強制・準拠状況・イニシアチブ）、リソースロック（削除不可・読み取り専用、所有者でもロックを外すまで削除できない）、RBAC・Policy・ロックの違い、Service Trust Portal | RBACの詳細（ar9） |
| l-mg4 | mgmt | 管理ツールとAzure Arc | Azure portal、Azure Cloud Shell（Bash・PowerShell）、Azure CLI、Azure PowerShell、使い分け、Azure Arc（Azure外のサーバー・Kubernetes等をAzureから管理） | IaC（mg5） |
| l-mg5 | mgmt | IaCとARM | Infrastructure as Codeの考え方と利点、Azure Resource Manager（すべての操作が通る管理層）、ARMテンプレート（宣言型・JSON）、Bicep（ARMテンプレートより簡潔な宣言型言語） | コマンドや構文の暗記（作らない） |
| l-mg6 | mgmt | 監視とアドバイス | Azure Advisor（推奨）、Azure Service Health（Azure status・Service Health・Resource Healthの3つの違い）、Azure Monitor（メトリック・ログ）、Log Analytics、アラート、Application Insights | コスト分析（mg2） |
| l-cs1 | mgmt | 総まとめ：要件から選ぶ | 全範囲をまたぐ場面判断（要件→サービス・冗長性・接続・ガバナンス手段の選択）。問題ごとに domain は本来の領域（cloud/arch/mgmt）を付ける。本文は「選び方の判断表」中心 | 新しい知識は増やさない |
