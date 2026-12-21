# l-rs8 修正記録

- 修正した指摘：2件（対象5問）。未修正：0件。
- b-rs8-05、q-rs8-05：Glueのワークフローも条件分岐などを扱えるため、幅広いAWSサービスのAPIを組み合わせる要件を明示し、本文・カード・解説を修正。
- b-rs8-06、q-rs8-06、d-rs8-05：Glueも対応SaaSからデータを取り込め、ビジュアルETLも利用できるため、コード不要という条件だけでは排除できない。正解位置を保ってGlueをService Catalogに差し替え、本文・カードと説明を整合させた。
- 機械チェックは修正前からOKで、短い解説の指摘はなし。修正後も再実行して確認。

根拠：[Glueのワークフロー](https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html)、[Step Functionsのサービス連携](https://docs.aws.amazon.com/step-functions/latest/dg/integrate-services.html)、[GlueのSalesforce接続](https://docs.aws.amazon.com/glue/latest/dg/connecting-to-data-salesforce.html)、[AppFlowの概要](https://docs.aws.amazon.com/appflow/latest/userguide/what-is-appflow.html)。
