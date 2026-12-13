本文だけで解けた: 40/40

b-sc5-11、q-sc5-09、q-sc5-10、d-sc5-10 | C | Object Lockで同じキーへの新規書き込みは防げない。 | 設問・解説・本文・カードを「保護されたバージョンの削除・変更を防ぐ」と修正する。[AWS公式](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)

d-sc5-01 | C | バケットキー使用時、KMS監査と鍵ポリシー評価は従来どおりではない。 | 再利用時はKMS呼び出し・ポリシー再評価がなく、監査イベントも減ると明記する。[AWS公式](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html)

q-sc5-15 | C | Vault Lockの猶予期間中は管理者がロックを解除できる。 | 設問・解説・本文・カードに、猶予期間終了後にロックが変更不能になる条件を加える。[AWS公式](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html)