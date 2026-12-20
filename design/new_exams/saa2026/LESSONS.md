# SAA-C03 追加レッスン（2026-12-21）
出典：公式試験ガイド「In-scope AWS services」（https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/saa-03-in-scope-services.html）。既存25レッスンのどこにも名前が出てこない対象サービスを2レッスンにまとめる。
「扱う」は全部、少なくとも1問の主題にする。既存レッスンで扱うサービスは比較の相手（誤答・対比）に使ってよいが、主題にしない。
領域ID：secure／resilient／performance／cost（既存と同じ）。

| ID | 領域 | タイトル案 | 扱う | 扱わない（担当） |
|---|---|---|---|---|
| l-pf7 | performance | AI・機械学習のマネージドサービス | 「自前でモデルを作らずに使う」設計の考え方、Amazon Comprehend（テキストの感情・エンティティ・PII検出）、Amazon Rekognition（画像・動画の分析）、Amazon Textract（文書から文字・表・フォームの抽出。OCRとの違い）、Amazon Transcribe（音声→テキスト）、Amazon Polly（テキスト→音声）、Amazon Translate（翻訳）、Amazon SageMaker AI（独自モデルの構築・学習・デプロイ）、マネージドAIサービスと SageMaker AI の使い分け（運用負荷・カスタマイズ性）、S3・Lambda・Step Functions と組み合わせたイベント駆動の処理（例：S3 にアップロード→Textract→DynamoDB） | 分析基盤 Glue・Athena（既存 pf6） |
| l-rs8 | resilient | 移行・運用ガバナンスと周辺サービス | 移行：AWS Application Discovery Service（オンプレの把握）と AWS Application Migration Service（リホスト）の違い、VMware Cloud on AWS、AWS Data Pipeline と AWS Glue の関係は一言（新規は Glue・Step Functions が中心）、Amazon AppFlow（SaaS とのデータ連携）、AWS Data Exchange（外部データの購読）／運用・ガバナンス：AWS Service Catalog（承認済み構成の提供）、AWS License Manager、AWS Health Dashboard（AWS 側のイベント）、AWS Well-Architected Tool（6つの柱でのレビュー）、Amazon Managed Service for Prometheus と Amazon Managed Grafana（コンテナのメトリクス監視）、AWS Proton（プラットフォームチームのテンプレート）／開発・配信：AWS Amplify（フロントエンドとモバイルのホスティング）、AWS Device Farm（実機テスト）、AWS Serverless Application Repository、Amazon EKS Distro | DMS・Schema Conversion（既存 pf3）、DataSync・Snow（既存 pf6） |

## 既存25レッスンのランダム問題（ドリル）の追加
各レッスンを10問→20問に（qd-<略>-01〜10）。DRILL_SPEC.md。

## 注意
- AWS Data Pipeline は新規利用の受付を終了している。AWS Proton なども提供状況が変わっている可能性がある。**提供終了・新規受付終了・不確かなものは正解にしない**（「新規の設計では〜を使う」の対比として一言触れるだけ）。確かめられる環境なら AWS 公式ドキュメントで確認する。
