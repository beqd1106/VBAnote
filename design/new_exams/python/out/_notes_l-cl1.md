# l-cl1 メモ（書く係）

- check.py：OK {0: 10, 1: 10, 2: 10, 3: 10}。本文 8,997字・7節。コードを含む問題 25問、run 付き 20問（うち choice:false 5問＝例外を説明文の選択肢で問うもの）。
- run の付かないコード（カードのカウンター、穴埋め q-cl1-13・d-cl1-02・d-cl1-03 の各候補、b-cl1-11・b-cl1-12 の各呼び出し、Team.members = [] の動き、__init__ が値を返すと TypeError、nonlocal をモジュールで使うと SyntaxError）は py39 で実際に動かして確かめた。
- 穴埋め問題（q-cl1-13・d-cl1-02・d-cl1-03）は、コードの中の空欄を「# （ア）」というコメント行で示した（文法チェックを通すため）。q-cl1-13 はコメント行の下の return が見た目上 __init__ の続きになるが、空欄に def 行が入る前提の問題文なので読者が迷わないかは採点係に見てほしい。
- 前のレッスンとの組み合わせ：q-cl1-06（f文字列・内包表記）、q-cl1-15（辞書・try/except KeyError）、d-cl1-07（内包表記）、d-cl1-09（sort の key に lambda）。
- 誤り探し（否定）は d-cl1-01・d-cl1-06 の2問。
- UnboundLocalError は NameError の一種と本文・カードに明記（例外の型名で問う方針どおり、runner は UnboundLocalError と出す）。
- 教材の例（scope_test・MyClass の i=12345・Complex・Dog の tricks・Bag）は使わず、店舗・商品・部署・在庫の例で書いた。
- 継承・super・プライベート変数・イテレータ（cl2 の担当）は問題にしていない。
