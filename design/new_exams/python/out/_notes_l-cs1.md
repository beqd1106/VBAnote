# l-cs1 総合：コードを読んで答える メモ（書く係）
- check.py: OK {0: 10, 1: 10, 2: 10, 3: 10}。本文 8,668字・7節（9,000字以内）。python のコードを含む問題23・run 付き23（b-03・q-08 は例外を選ぶので choice:false）。否定問題は b-10・d-06 の2問。
- 領域の配分（OUTLINE の比率に合わせた）：basics 9・control 9・data 7・errors 6・stdlib 5・modules 4。lesson.domain は integrate.py が領域IDを要求するため basics にした（問題は各自の領域）。
- 4つの候補から選ぶ問題：d-04（関数定義）・d-05（辞書の内包表記）。py39 で確認済み：d-04 は 1100.0／SyntaxError／TypeError／TypeError、d-05 は {'pen': 120, 'pad': 300}／ValueError／SyntaxError／{'pen', 'pad'}。
- 対話モード：b-02（_ は代入では変わらない）。本文の >>> の例も同じ考えで追って確認。
- ファイルを作る準備コードは使っていない（open/write の問題なし。入出力は f文字列 q-13 と json d-10）。
- 選択肢の末尾「)」対策：d-04 は return 式を price + price * tax にして括弧で終わらないようにした。
- check.py が b-01 を l-bs1 と同じ問題文と判定したため、問題文を変えた（中身は Python の特徴）。
- 気になる点：本文で glob は扱っていない（b-15 の誤答の説明とカードに1文だけ）。b-14 の「メソッドの中から self を付けて読み書きできる」はカードにはあるが、本文はクラス変数の共有の例のみ。
