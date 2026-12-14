# l-sc5 第2回修正結果（2026-12-14）

- 採点指摘：3件（対象問題ID：6問）
- 直した件数：3件（すべて修正。あわせて同内容の関連箇所・言い切り表現も統一）
- 直さなかった件数：0件（該当なし）

## 修正内容

1. **S3 Object Lock の保護範囲（C指摘：`b-sc5-11`、`q-sc5-09`、`q-sc5-10`、`d-sc5-10`）**
   - 同じキー名への新規バージョン書き込み自体は防げない仕様に合わせ、設問・解説・×の理由・ヒントを「保護されたバージョンの削除・変更を防ぐ」表現へ修正。
   - 同じ内容を扱う関連問題（`b-sc5-13` の×の理由、`d-sc5-06` の選択肢・解説）、本文（`Amazon S3のデータ保護とアクセス管理`、`AWS Backupによる一元的なバックアップ保護`、`要件の言葉と選ぶ設計`）、カード（`Object Lockのモード`、`法的ホールドの使いどころ`、`S3保護との使い分け`）、用語集（`S3 Object Lock`）もすべて同じ表現に統一。

2. **S3バケットキー利用時のKMS呼び出し・ポリシー再評価・監査イベント（C指摘：`d-sc5-01`）**
   - 設問を「SSE-KMSの利用を継続しつつ、一時キー再利用によるKMS監査イベント数の減少は許容できる前提」へ改め、正解が1つに決まる形にした。
   - 解説・本文（`Amazon S3の暗号化方式の選び方`、`要件の言葉と選ぶ設計`）・カード（`S3バケットキー`）に、一時キーの再利用時はKMS呼び出しとキーポリシーの再評価が行われず、CloudTrailのKMS監査イベントも減る旨を明記。ヒント（`d-sc5-01`）も整合させた。

3. **AWS Backup Vault Lock の猶予期間（C指摘：`q-sc5-15`）**
   - 猶予期間中は管理者がロックを変更・解除でき、猶予期間終了後にロックが変更不能になる条件を、設問・選択肢・解説・ヒント、本文（`AWS Backupによる一元的なバックアップ保護`、`要件の言葉と選ぶ設計`）、カード（`Vault Lockの保護`）、用語集（`AWS Backup Vault Lock`）へ反映。

4. **言い切り表現の調整（FIX2.md ルール3）**
   - `aws:SecureTransport` による平文通信の拒否について、本文（`AWS Certificate Managerと転送時の暗号化`）・解説（`q-sc5-08`）・カード（`S3のHTTPS通信の強制`）の「確実に遮断」を「拒否」へ調整。

## 確認した公式資料
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html
- https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html
