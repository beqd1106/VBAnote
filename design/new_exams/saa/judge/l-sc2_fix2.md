# l-sc2 第2回修正記録（2026-12-14）

- 直した指摘：3件（`l-sc2_final.md` の指摘3件すべて修正）
- 直さなかった指摘：0件

## 指摘ごとの修正内容
1. **b-sc2-08（C：カードが外部IdP無効化だけで一括遮断できると断定）**
   - カード「権限セットと外部IdP連携」を修正し、外部IdP側での無効化で止められるのは新規サインインであり、即時遮断には既存セッションの停止や発行済みロール認証情報の権限失効も必要である旨を明記（132字）。
   - 整合のため、本文第4節「AWS IAM Identity Centerと社内アクセスの統合」にも同様の説明を追記。
2. **q-sc2-06（C：解説が外部IdP無効化だけでアクセスを遮断できると断定）**
   - 解説を修正し、外部IdPの無効化による新規サインインの停止と、即時遮断に必要な既存セッションの停止・発行済みロール認証情報の権限失効を区別して記述。
3. **d-sc2-07（C：正しい選択肢が外部IdP無効化だけで一括遮断すると断定）**
   - 選択肢（インデックス1）に、IdP無効化に加えて既存セッションと発行済みロール認証情報の失効を行う旨を明記。
   - 該当の誤答理由（`wrongChoiceExplanations["1"]`）も同じ正確な表現に統一し、解説の重複語（「運用する運用は」→「運用する設計は」）も調整。

## 併せて行った表現の整合・言い切りすぎ修正
- 本文第1節・`q-sc2-01` 解説・カード「単一アカウント分割との違い」の「確実に遮断／切り分ける」を、アカウント分離の実態に沿った表現（「アカウント単位で強く分離」「明確に切り分ける」等）に修正。
- `q-sc2-14` 解説の「必ず〜するのが原則です」から不要な断定語「必ず」を削除。
- 本文第2節・`b-sc2-03` 解説・カード「SCPの適用範囲と例外」で、サービスにリンクされたロールの例外と矛盾しないよう「すべての／全IAMユーザー・ロール」を「通常のIAMユーザー・ロール」に統一。

## 確認した公式ドキュメント
- [Revoke user permissions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/revoke-user-permissions.html)
- [End active sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/end-active-sessions.html)
- [Prerequisites for revoking user permissions](https://docs.aws.amazon.com/singlesignon/latest/userguide/prereqs-revoking-user-permissions.html)
