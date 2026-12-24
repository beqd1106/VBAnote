# l-ct2 メモ（break・continue・else・pass）
- check.py: OK。正解位置 {0:10, 1:10, 2:10, 3:10}。本文 6,948字・6節。コードを含む問題 22問、run 付き 18問。
- run の付かないコード（q-ct2-14 の置き換え4案、q-ct2-15 のリスト4案、d-ct2-04 のア〜エ、d-ct2-07 の文法エラー、カードの continue 例）は Python 3.9 で動かして確かめた。
- d-ct2-04・d-ct2-07 は問題文にア〜エのコードを並べ、選択肢を「ア」〜「エ」にした（4つのコード候補から選ぶ型）。×の理由ではラベルに触れず、中身で説明している。
- d-ct2-07 は syntaxErrorOK: true（コメントだけのブロックの IndentationError）。
- q-ct2-14 の誤答は check.py の「選択肢末尾の括弧書き」判定を避けるため print(line) ではなく line = 'x' にした。
- try の else は本文で1文だけ（ループの else 節の節の最後）。b-ct2-12・d-ct2-10 で違いを問う。
- 関数・クラスでの pass は本文で1文触れるだけで、問題にはしていない。
- 『Pythonチュートリアル』の素数の for-else、while True: pass、偶数の continue の例は使っていない（名簿検索・注文処理・在庫などオリジナル）。
