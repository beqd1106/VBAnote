あなたは AWS 認定ソリューションアーキテクト – アソシエイト（SAA-C03）の学習アプリの編集者です。次の2つのファイルを作って保存してください。コマンドは実行できないので、ファイルの読み書きだけで行います。日本語で。

参考に読むもの：
- 形式の見本：design/new_exams/az900/terms.json と design/new_exams/az900/services.json（同じキー・同じ形にそろえる）
- 出題範囲：design/new_exams/saa/OUTLINE.md、レッスン一覧：design/new_exams/saa/LESSONS.md、書き方のルール：design/new_exams/saa/SPEC.md
- 領域（domain）は secure / resilient / performance / cost の4つだけを使う。

1. design/new_exams/saa/terms.json：用語 44 件の配列。
   - 最初の6件は id が t-key1〜t-key6 の「最重要の用語」：AWS Well-Architected フレームワーク、マルチAZ配置、IAM ロール、Amazon VPC のサブネット設計（パブリック／プライベート）、Auto Scaling、Amazon S3 のストレージクラス。
   - 残り38件は id を t-xxx（英小文字の短い名前、重複なし）にして、SAA でよく問われる用語・考え方（最小権限、SCP、KMS、RPO/RTO、DR戦略、疎結合、キャッシュ、リードレプリカ、ゲートウェイエンドポイント、Savings Plans、スポットインスタンス など）から選ぶ。
   - 各キー：term, shortDescription（1文）, beginnerExplanation（2〜3文、初心者向け）, useCase（実務の使い方1文）, examPoint（試験で問われる見分け方1〜2文）, relatedServices（3件程度）, domain, difficulty（1〜3）。
2. design/new_exams/saa/services.json：AWS サービス 60 件の配列。各キー：id（s-001〜）, name（現行の正式名称）, category（コンピューティング／ストレージ／データベース／ネットワーク／セキュリティ／アプリ連携／分析／管理・運用／移行 など）, oneLiner（何をするサービスか1文）, domain。

守ること：
- 現行の名称を使う（IAM Identity Center、Amazon Data Firehose、Amazon OpenSearch Service、Amazon Quick など。廃止・改称前の名前を主にしない）。
- 料金・上限・SLA などの具体的な数値は書かない。言い切りすぎない（例外がある所は「原則」「多くの場合」）。
- 自信がない内容は入れない。
- JSON として正しく保存する（UTF-8）。最後に、作った件数を短く答える。
