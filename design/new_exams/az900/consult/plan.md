# 相談：資格学習iOSアプリ「資格note」に Microsoft AZ-900（Azure Fundamentals）を追加する設計

## 前提
- 既存アプリは10資格（ITパスポート・基本情報・AWS CLF・PMOS等）。資格ごとに：レッスン（本文5〜7節）＋1レッスン40問（基礎15・標準15・ドリル10）、カード（要点＋確認クイズ）、3段ヒント、用語集・頻出キーワード一覧、模試（本番形式）、申込ページへのリンク、学習ロードマップ（週ごと）、合格前チェックリスト。
- 社内（AIコンサル会社の新入社員中心）の資格取得支援で使う。初学者が多い。正確さ最優先。
- 公式の出題範囲（2026-07-20現在）：①クラウドの概念 25–30％ ②Azureのアーキテクチャとサービス 35–40％ ③Azureの管理とガバナンス 30–35％。本番45分・700点合格・日本語あり。

## レッスン案（17本・680問）
クラウドの概念（cloud）
- l-cc1 クラウドとは・共同責任モデル
- l-cc2 クラウドモデル（パブリック/プライベート/ハイブリッド）・従量課金・サーバーレス
- l-cc3 クラウドの利点（高可用性・スケーラビリティ・信頼性・予測可能性・セキュリティ/ガバナンス・管理性）
- l-cc4 IaaS / PaaS / SaaS とユースケース
アーキテクチャとサービス（arch）
- l-ar1 物理インフラ：リージョン・リージョンペア・ソブリンリージョン・可用性ゾーン・データセンター
- l-ar2 管理の階層：リソース・リソースグループ・サブスクリプション・管理グループ
- l-ar3 コンピューティング：VM・VM Scale Sets・可用性セット・Azure Virtual Desktop・コンテナー・Functions・App Service
- l-ar4 ネットワーク：VNet・サブネット・ピアリング・Azure DNS・VPN Gateway・ExpressRoute・パブリック/プライベートエンドポイント
- l-ar5 ストレージ：サービス（Blob/Files/Queue/Table/Disk）・アクセス層・冗長性・ストレージアカウントの種類
- l-ar6 データの移動と移行：AzCopy・Storage Explorer・Azure File Sync・Azure Migrate・Data Box
- l-ar7 ID：Microsoft Entra ID・Entra Domain Services・SSO/MFA/パスワードレス・外部ID・条件付きアクセス
- l-ar8 セキュリティ：RBAC・ゼロトラスト・多層防御・Microsoft Defender for Cloud
管理とガバナンス（mgmt）
- l-mg1 コスト：コストの要因・料金計算ツール・Cost Management・タグ
- l-mg2 ガバナンス：Microsoft Purview・Azure Policy・リソースロック
- l-mg3 管理とデプロイ：Azure portal・Cloud Shell・Azure CLI・Azure PowerShell・Azure Arc・IaC・ARMとARMテンプレート
- l-mg4 監視：Azure Advisor・Azure Service Health・Azure Monitor（Log Analytics・アラート・Application Insights）
総まとめ
- l-cs1 場面で選ぶ総合問題（要件からサービス・冗長性・ガバナンス手段を選ぶ）

## 作り方
- 1レッスンずつ執筆係（AI）が本文＋40問＋カード＋ヒント＋用語を書く→機械チェック（重複・正解だけ長い・正解位置の偏り・ヒントの答えばれ）→別のAIが本文だけで40問解けるか・事実誤りを判定→直す。
- 数値（SLA%・価格・上限値）は原則出さない。名称変更（Azure AD→Entra ID 等）は新名称で、旧名称は補足。
- 模試：本番は問題数非公開（目安40〜60問）なので50問・45分・正答率70%目安で運用案。

## 聞きたいこと（独立に考えて、Claudeの案に引っぱられずに）
1. レッスン分割・配分に構造的な抜け・偏りはあるか（配点比と問題数の釣り合い、初学者の順序）
2. AZ-900で初学者が特に間違えやすい・教材で誤りやすい事実（古い情報・名称変更・紛らわしい対）を10個
3. 本番の出題形式（はい/いいえ、ドロップダウン、ドラッグ等）を択一式アプリでどう扱うか
4. ほかに入れるべきもの、やめるべきもの
日本語で、各項目は箇条書き・簡潔に。
