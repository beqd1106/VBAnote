本文だけで解けた: 40/40

l-rs3 | C | ECRの別アカウント共有はリポジトリポリシーだけでは完結しない。 | 取得側のIAM権限と認証権限も必要と明記する。 [AWS公式](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html)

q-rs3-06 | C | 同一EC2上ではタスクロールだけで他タスクからのアクセスを防げない。 | 強い分離が必要なら別ホストやFargateを使う条件を加える。 [AWS公式](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html)

d-rs3-07 | C | 同一ノードではPod単位のIAMロールだけでアクセス遮断を保証できない。 | IMDS制限と、必要に応じたノード分離を条件に加える。 [AWS公式](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html)