本文だけで解けた: 40/40

q-rs1-03 | C | FIFOだけでは重複処理を完全には防げない。[AWS公式](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/designing-for-outage-recovery-scenarios.html) | 正解に受信側の冪等処理を加え、本文・解説も修正する。

b-rs1-05 | C | FIFOの順序保証はグループ内に限られる。[AWS公式](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html) | 正解・解説・本文にグループ内の順序保証と明記する。

b-rs1-06 | C | 可視性タイムアウト中も重複受信は起こりうる。[AWS公式](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) | 「防ぐ」を「起こりにくくする」に改め、冪等処理を補足する。

q-rs1-10 | C | SaaSがEventBridgeの連携対象とは限らない。[AWS公式](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-saas.html) | 問題文に、対象SaaSがパートナーイベントに対応すると明記する。

d-rs1-03 | C | 同一グループでも複数件を一括受信できる。[AWS公式](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html) | 解説・本文の「1つずつ処理」を改め、受信側の順序制御を補足する。