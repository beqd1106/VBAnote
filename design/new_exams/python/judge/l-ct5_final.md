本文だけで解けた: 40/40

重大な指摘なし

確認メモ:
- 本文・カード・問題のコード例（run 付き・なしとも）を Python 3.9 で実行。出力は本文の記載、各問題の run.stdout、正解の選択肢と一致（PEP 8 の長い式の例は断片のため単独では実行不可＝説明用）。
- SyntaxError / TypeError と書かれた各記述（def f(x): -> int、lambda m[1]: m、lambda 内の return・if 文、key=len()・key='len'・key=lambda w: len）も実際にその例外になることを確認。
- 同値の並び（sorted の安定性、reverse=True、max/min の先頭優先）の記述も実際の動作と一致。
- 教材文章の写し（F）、選択肢だけで当たる問題（X）、解説と正解の矛盾（E）は見当たらない。
