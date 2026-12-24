# l-sl2 標準ライブラリめぐり2 メモ（書く係）
- check.py: OK {0: 10, 1: 10, 2: 10, 3: 10}。本文 8,993字・7節。コードを含む問題 24・run 付き 15（例外を問う q-03・q-11・d-09 は choice:false）。否定問題 3（d-03・d-05・d-08）。
- run の付かないコードも py39 で確認済み：b-04（差は timedelta）、q-08 の4候補（encode だけ成功／text・str(text) は TypeError／decompress は zlib.error）、q-12 の4候補（setup に文字列だけ成功／リスト・整数は ValueError／文と準備を逆にすると UnboundLocalError）、q-13 の4候補（// だけ通る。/ は 1100.0、str と f'…円' は引用符付きで不一致）、q-14（getTestCaseNames で test_add・test_empty の2つ）、d-07（2つとも失敗）、d-10（%Y だけ一致、%y は 270105、str は 2027-01-05、date + str は TypeError）、本文の doctest 例（// で2つとも通る・/ なら 750.0 と 333.3333333333333）。
- 1000 * 1.1 は Python 3.9 で 1100.0（誤差は出ない）ので、doctest の失敗例は「小数で表示される」理由にそろえた。
- 範囲の判断：urllib.request・smtplib は役割だけ（コードは本文に構文だけの例1つ、実行なし）。sqlite3 は役割だけ（runner が sqlite3.connect を止めるため）。csv は「電池付属」の例として reader が文字列を返す点だけ問う（q-15・d-09）。strptime は b-06 の誤答と本文1文だけ。profile/pstats は役割だけ。timeit の globals 引数は扱わない（runner では __main__ が runner 自身なので from __main__ import も使わない）。
- 本文の unittest・doctest のコード例は、unittest.main() を runner で動かせないため、出力を付けず構文確認だけ。結果（何も表示されない・OK・FAILED）は文で書いた。
- check.py のくせ対策：コード候補を選ぶ問題（b-05・q-08・q-12・q-13・d-10）は選択肢の末尾に「と書く」を付けた。選択肢の行頭に「# 」を置くと見出し扱いになるので避けた。
