本文だけで解けた: 40/40
指摘なし

（確認の記録）
- 本文・問題のpythonコード（本文14ブロック＋問題コード付き問題）をPython 3.9で実行し、本文のtext出力・run.stdoutと一致を確認（文字化けは端末の文字コードだけで、構造・数値は全一致）。
- 本文で述べる例外（append(1,2)・extend(1)・pop('x')・数値と文字列の混在sort＝TypeError／空pop・範囲外pop・空dequeのpopleft＝IndexError／insert(-1)・insert(10)の位置／index(x,start)の返す番号／copy().sort()がNone）も3.9で実測して一致。
- 選択肢ごとの誤答の理由（wrongChoiceExplanations）も各問のコードと突き合わせて矛盾なし。

（任意の参考メモ・指摘ではない）
cards | 参考 | カードの ex が問題と同じ数値・文を使う（insert(-1,25)・remove(1)・'OK'・index('×',2)・key=len 等） | 学習効果を保つなら、カードの例は問題と別の値にする案
