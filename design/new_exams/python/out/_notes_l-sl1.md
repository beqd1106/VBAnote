# l-sl1 標準ライブラリめぐり1 メモ（書く係）
- check.py: OK {0: 10, 1: 10, 2: 10, 3: 10}。本文 8,983字・7節。python のコードを含む問題21・run 付き17（動きを問う q-05・q-11・q-13・q-15 は choice:false）。否定問題は d-01・d-09 の2問。
- glob は実行検査のためにファイルを作る準備コードを問題文に入れず、フォルダの中身を文で書いて run なしの形（q-01・q-02）にした。py39 で一時フォルダに同名ファイルを作って結果を確認済み（sales_0?.csv → sales_04/05 のみ、*.xlsx → []）。本文の glob・os.getcwd・random は >>> の対話例（実行検査なし）。
- run の付かないコードも py39 で確認済み：d-02 の4候補（TypeError・15・6・0）、d-06（choice(E,3)・randrange(E,3) は TypeError）、d-07（argv[1]+1 TypeError・int(argv[0]) ValueError・argv[2] で 5・正解 2025）、d-08（from os import * 後の open(...,'w') は TypeError）、d-09（len('\b')=1）、q-12 の範囲（randrange(6)=0〜5・(1,7)=1〜6・(1,6)=1〜5・int(random()*6)=0〜5）、argparse の default。
- sys.argv の本文例は「$ python …」で始まる text にして実行検査の対象外にした（runner の argv はスクリプト名が違うため）。
- 注意：Windows の glob は大文字小文字を区別しない（*.csv が X.CSV にも合う）。問題では大文字の拡張子を使わず、この点には触れていない。
- 範囲の判断：shutil・os.system は存在だけ（os.system は b-02 の誤答の説明のみ）。pvariance は分散の比較に本文・カードで1文、q-15 の誤答の説明に使っただけで正解にはしていない。random.seed は本文で1文だけ。
