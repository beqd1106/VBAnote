本文だけで解けた: 40/40
重大な指摘なし

確認メモ（Python 3.9 で実行。ファイルは scratchpad の lsl2 フォルダ）
- 本文・カードのコード例（csv・date/timedelta・strftime・datetime の差・zlib・gzip・timeit・doctest・unittest）はすべて本文の結果と一致。
- 本文の例外の記述も一致：'8'*'3' TypeError、int('佐藤') ValueError、date+14 TypeError、timedelta(months=1) TypeError、date(2027,1,35) ValueError、str を compress で TypeError、timeit にリストや数値を渡すと ValueError、timeit の文字列から変数が見えず NameError。
- doctest：testmod は何も表示せず通る。/ に変えると 750.0 と 333.3333333333333 で Failed example・Expected・Got が出る。
- unittest：本文の例は OK（4つ）。test で始まらない check_total・stock_test は実行されない（q-sl2-14 は2つ）。
- run の付かない問題も実行して正解と一致：b-sl2-04/05、q-sl2-08/12/13/14、d-sl2-03/05/06/07/08/10。短いデータの圧縮は b'ab' が 2→10 バイトで、d-sl2-05 の正解どおり。
- 問題の run 付き出力も全て実際の出力と一致。
