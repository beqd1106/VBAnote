本文だけで解けた: 40/40

b-rs2-15 | A | ElastiCacheもキーごとのTTLを設定できる。 | DynamoDBを選ぶ根拠として永続性などを要件に加える。 [AWS公式](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SupportedCommands.html)

b-rs2-01 | C | 本文はLambdaをアクセスゼロなら無課金と断定。 | プロビジョニング済み同時実行は待機中も課金されると補足する。 [AWS公式](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html)

b-rs2-11、d-rs2-09 | C | 本文・カードは各ステップの厳密に1回を無条件に保証すると断定。 | リトライや再実行では重複し得ると明記し、決済の冪等性も説明する。 [AWS公式](https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html)

q-rs2-11 | C | 本文・解説は承認待ちでタイムアウトを心配せずに済むと断定。 | Standardの最大実行期間は1年で、設定したタイムアウトも適用されると明記する。 [AWS公式](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html)