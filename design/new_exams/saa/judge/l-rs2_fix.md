# l-rs2 修正記録

- 採点指摘16件を修正、修正しなかった指摘0件。
- b-rs2-01、08、15、q-rs2-02、03、05、15、d-rs2-08：問題文や選択肢を調整し、語の一致や選択肢の見た目だけで絞りにくくした。b-rs2-15は期限管理と保存先の要件を明確にした。
- b-rs2-02、13、14、15、q-rs2-02、03、04、07、15、d-rs2-05、06、07：ヒントを比較の軸や着眼点に改めた。
- 併せてTTLの削除は即時とは限らずアプリ側で期限を確認する必要があること、使用量プランの制限はベストエフォートであることを本文とカードに補足した。根拠：[DynamoDBのTTL](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html)、[API Gatewayの使用量プラン](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html)。
- 検証：check.py l-rs2 はOK。正解位置は各10問。
