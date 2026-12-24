# l-er2 確認メモ（2026-12-24）

- check.py 1行目 OK。正解位置 {0:10, 1:10, 2:10, 3:10}。コードを含む問題 24問、run 付き 23問（例外で止まる・説明の選択肢にした choice:false は b-12・q-10・d-04）。
- 本文 8,999字で SPEC の上限 9,000字ぎりぎり。直しで本文を足すときは、どこかを削る必要がある。
- run の付かないコードは py39 で個別に確かめた：q-14 の with の誤った3つ（= 代入・as の位置・to）はどれも SyntaxError、d-05 の「raise X, e」は SyntaxError、from None は __cause__ が None、前後逆は ValueError が送出され InputError が原因になる。b-11 の誤答3つ（継承なしのクラス・関数・文字列）はどれも raise で TypeError。b-10 の文字列 raise は TypeError。d-10 の pass/return は None を返して例外が消え、raise RuntimeError は型が変わる。
- 「例外」という語を含むコード問題は check.py が run を求めるので、説明の選択肢にした問題は choice:false で実行結果だけ確かめている。
- __context__（自動の連鎖）と __suppress_context__ のうち、本文・問題で扱ったのは __context__ と __cause__ だけ。from None のとき __context__ には元の例外が残るが、それは問わない（本文にも書いていない）。
- with 文の __enter__/__exit__ はクラスの知識（cl1 以降）が要るので書いていない。「決まった後片付けの手順を持つオブジェクト」とだけ説明した。
- ユーザー定義例外は class 名前(Exception): pass の形だけ。__init__ を持つ例外クラスは cl1 の範囲なので出していない。
- 否定の問題は d-01・d-02 の2問。コード候補から選ぶ問題は b-11・q-14・d-05・d-10。前のレッスンとの組み合わせは q-02（関数）、q-12（内包表記・print の end）、q-15（for・break）、d-03（for）、d-08（辞書・関数）、d-09（リスト）。
- 対話モード（>>>）の例は使っていない（basics 以外のため必須ではない）。
