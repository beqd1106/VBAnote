# l-sl3 標準ライブラリめぐりPartII メモ（書く係）
- check.py: OK {0: 10, 1: 10, 2: 10, 3: 10}。コードを含む問題23・run 付き20（q-04・q-13・d-09 は例外を問うので choice:false）。本文 8,976字・7節。summary 117字。
- run の付かないコードも py39 で確認済み：d-06 の4式（文字列から作った Decimal の式だけ True、Decimal(0.1) 版と float 版は False、Decimal+float は TypeError）、d-07 の4候補（'単価$$$price の $item' だけ「単価$500 の ペン」、$$price→単価$price、$price→単価500、\$price→単価\500）、q-12 の4候補（Customer() だけ弱参照を作れる。list・dict・str は TypeError）、q-10（設定なしで WARNING と ERROR の2行が stderr に出る）、本文の対話例（locale は日本の地域設定の Windows で 'Japanese_Japan.932'・'1,234,567'、logging の既定出力）。
- logging は既定の出力先が標準エラー出力なので check.py の run では見られない。run で確かめる例（本文・q-09）は basicConfig(stream=sys.stdout, ...) を使い、既定の動きは >>> の対話例（本文）と run なしの q-10 にした。q-10 の問題文は「画面に現れる」と書いた（stdout ではないため）。
- locale は結果が環境で変わるので、本文は対話例＋「環境で変わる」の注記だけにし、問題は役割を問う b-04 の1問だけ。
- pprint の辞書のキー並べ替え（sort_dicts の既定 True）は Python 3.9 の動きとして本文・q-05 に入れた。版で変わりうる点なので、本文には「Python 3.9 の pprint は」と書いた。
- weakref の WeakValueDictionary の項目がすぐ消えるのは CPython の参照カウントによる。本文・カード・q-11 には「標準の Python（CPython）では」と書いた。
- 扱わなかったもの：Template の delimiter を変える派生クラス、struct の書式記号のうち <・H・I 以外、threading の Lock・Event、logging の設定ファイル、decimal の quantize・丸めの方式（本文で触れていない）。
- 教材（チュートリアル11章）の例（set('supercalifragilistic…')、0.70*1.05、1.00 % 0.10、prec=36 の 1/7、array('H',[4000,10,700,22222]) など）とは別の値・題材にした。
- check.py のくせ対策：選択肢の末尾が「)」になる問題（q-07・q-12・d-06）は、出力に len を足す・「と書く」「の式」を付ける形にした。
