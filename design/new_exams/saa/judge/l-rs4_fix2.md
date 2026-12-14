# l-rs4 第2回修正結果

最終採点の指摘3件中、3件を修正、直さなかった指摘は0件。

- 指摘1（C・`lesson.sections`「複数AZへの分散と水平・垂直スケール」）：水平スケールの「上限を気にせず柔軟に拡張できます」を「クォータや利用可能な容量の範囲内で柔軟に拡張できます」に修正。あわせて `cards`「水平と垂直スケール」も同表現にそろえた。
- 指摘2（C・`lesson.sections`「Amazon EC2 Auto Scaling の基本と自動復旧」）：既定では通常のEC2ステータスチェック（ハードウェア・OS・EBSの稼働確認）のみが使われ、アプリ停止をそのままでは検知できないと限定し、ELBヘルスチェック有効化とあわせてEC2側のアプリケーションステータスチェックでも応答異常を検知できる旨を追記。`lesson.sections`「要件の言葉と選ぶ設計」、`b-rs4-11`（解説・ヒント）、`q-rs4-09`（解説）、`cards`「ELBヘルスチェック連携」もそろえた。
- 指摘3（C・`d-rs4-03`）：登録解除の遅延は待機時間に上限があり、超過するとエラーになり得るため処理の完了を必ず保証するものではなく、処理時間に合わせて設定する必要がある旨を `d-rs4-03`（問題文・正解選択肢・解説・ヒント）、`lesson.sections`「ヘルスチェック・クロスゾーン・セッション維持」「要件の言葉と選ぶ設計」、`b-rs4-08`・`b-rs4-12`（×の理由）、`cards`「登録解除の遅延」に反映して統一した。
- 追加修正（言い切り緩和）：`b-rs4-14`・`q-rs4-11` の解説で「確実に備えられます」「最も確実です」と言い切っていた表現を「抑えて備えられます」「最も適しています」に改めた。
- 直さなかった指摘：なし。

根拠：AWS公式 [EC2 Auto Scaling のクォータ](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-quotas.html)、[EC2 Auto Scaling のヘルスチェック概要](https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-checks-overview.html)、[ALB トラブルシューティング](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-troubleshooting.html)。
