本文だけで解けた: 39/40
b-cs1-07 | B | 誤答が「常に固定」「同期的に完了」など極端 | 実現可能だが疎結合の効果とは異なる選択肢にする
b-cs1-10 | C | [FIFOの順序保証](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html)はグループ単位 | 選択肢と解説に「同一メッセージグループ内」と明記する
q-cs1-08 | C | [FIFOでも二重処理は起こりうる](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/designing-for-outage-recovery-scenarios.html) | 解説に重複排除の5分間の制限と受信側のべき等性を追記する
q-cs1-09 | B | 他の選択肢は即削除・短期消滅など不適切と明白 | 再試行や隔離に関する実現可能な選択肢を加える
q-cs1-09 | C | [DLQ移動](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-dead-letter-queue.html)は失敗判定でなく受信回数に基づく | 解説の「失敗したものだけ」を「最大受信回数を超えたもの」に直す
d-cs1-04 | 本文で解けない/D | 本文に待機数を使う自動拡張の説明がなく、ヒントが答えを示す | 本文に待機数と拡張の関係を加え、ヒントは判断軸にとどめる
d-cs1-06 | C | [標準キュー](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html)では削除後も重複配信がありうる | 選択肢の「再処理を防ぐ」を「通常の再受信を抑える」に直す
d-cs1-10 | B | 正解以外は途中再開できないと選択肢に明記 | 途中再開できる複数案を提示し、比較条件を加える