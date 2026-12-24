# l-md2 入出力 メモ（書く係）
- check.py: OK {0: 10, 1: 10, 2: 10, 3: 10}。コードを含む問題23（python の囲み）・run 付き21（例外を問う q-07・d-04 は choice:false）。本文 8,987字・7節。
- ファイルを扱うコードは、runner の一時フォルダの中に相対パスで書き・読みするだけにした（削除・通信なし）。日本語を含むので open にはすべて encoding='utf-8' を付けた。
- run の付かないコードも py39 で確認済み：q-12 の4候補（str(total)+'\n' だけ成功、total+'\n'・write(total) は TypeError、print(total) はファイルに何も書かない）、d-02 の4候補（{0}{1}{2} の版だけ 4500円×1500=3円）、b-15 の json.loads(f)=TypeError・json.read=AttributeError、b-08 の 'r' で write=io.UnsupportedOperation（例外とだけ書いた）、b-01 の 'abc'f=SyntaxError。
- 範囲の判断：ensure_ascii=False と JSONDecodeError は本文とカードで1文ずつ触れただけで、問う問題は作っていない。str.format で {} と {0} を混ぜたときの ValueError、'x' モード、seek/tell、pickle は扱っていない。
- 'r+' は b-07 の誤答の説明と本文の箇条書き1行だけ。
- check.py のくせ対策：コード候補を選ぶ問題（b-15・q-12・d-02）は選択肢の末尾に「と書く」を付けた。
