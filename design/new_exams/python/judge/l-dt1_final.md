本文だけで解けた: 40/40

重大な指摘なし

確認の内容：
- 40問すべてを本文だけで解き、正解と一致した。
- 本文・カードのコード例と問題のコードを Python 3.9 で実行して照合した。出力・例外の種類（TypeError/ValueError/IndexError/AttributeError）はすべて記述どおり。
  - 本文の例（追加・取り除き・index/count/copy・浅いコピー・sort/sorted/key・None・関数への参照渡し・スタック・deque）
  - 本文の記述（insert(-1)・insert の範囲外・extend/append の引数2つ・pop に文字列・a[len(a):]=x・空の deque の popleft/pop）
  - カードの例（append/extend、extend('NG')、insert(-1,9)、remove('A')、ループ中の remove、index('a',1)=2、reverse、key=len、sorted('cab')）
  - 問題コード25問のうち run 付きすべて（run.stdout と一致）
- E（カードの例・説明と正解の矛盾）：直したカードの例を含め、矛盾なし。
- A・C・F・X：該当なし。
