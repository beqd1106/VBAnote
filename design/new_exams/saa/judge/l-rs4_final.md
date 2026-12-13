本文だけで解けた: 40/40

lesson.sections「複数AZへの分散と水平・垂直スケール」 | C | 「上限を気にせず拡張」は誤り。EC2には[クォータ](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-quotas.html)がある | クォータや利用可能容量の範囲内で拡張できると修正

lesson.sections「Amazon EC2 Auto Scaling の基本と自動復旧」 | C | [アプリケーションステータスチェック](https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-checks-overview.html)でも応答異常を検知できる | 通常のEC2チェックだけでは検知できないと限定し、同チェックにも触れる

d-rs4-03 | C | 登録解除の遅延は完了を保証せず、[待機時間超過でエラー](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-troubleshooting.html)になり得る | 本文・解説に待機時間の上限と、処理時間に合わせた設定の必要性を追記