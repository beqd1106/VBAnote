本文だけで解けた: 40/40

重大な指摘なし

## 確認の記録（Python 3.9 で実行）
- 本文のコード例 9 本（```python と ```text の組）：すべて本文の出力と一致。補足で動かした Report.header(self)+'売上' は [12月]売上、sum([True,False,True])=2、57//10*10=50、iter→next→list は [2] と []。いずれも本文・カードの記述どおり。
- run の付かない問題 d-cl2-01・02・03・06・07 を実行して確認：
  - d-cl2-01：ア super().__init__(self, name)＝TypeError（引数が1つ多い）、イ Staff.__init__(name)＝TypeError（name が足りない）、ウ self.__init__(name)＝TypeError（hours が足りない）、エ super().__init__(name)＝正常（佐藤 20）。正解エ、×の理由3つとも実際と一致。
  - d-cl2-02：isinstance(True,int)=True、issubclass(int,int)=True、isinstance(x,(int,float)) は int/float で True・str で False、type(派生インスタンス)==基底 は False。誤りは3番目で、正解（index 2）と一致。
  - d-cl2-03：c._C__total で読める（5）、c.__total は AttributeError、_ 1つは読める、前後に __ の名前（__x__）は置き換わらない。正解は2番目（index 1）で一致。×の理由も実際と一致。
  - d-cl2-06：ア=TypeError（int は反復できない）、イ=[2, 4]、ウ=[0, 2, 4]、エ=[[2, 4]]。正解イ、×の理由も一致。
  - d-cl2-07：ジェネレータ式は使い切ると2回目が空、(x for x in data) は generator でタプルではない、sum((x for x in data)) も sum(x for x in data) も動く（括弧は省略可）。正解は1番目（index 0）で一致。
- 根拠が本文に残っているか：上の5問はいずれも、本文（super() の書き間違い一覧／isinstance・type・bool の段落／名前修飾の段落／yield と return の違い／ジェネレータ式の段落）に判断材料が残っている。
- 本文だけで解いた40問は、正解と食い違いなし。×の理由・解説・カードと本文の矛盾も見当たらない。

## 軽い所見（重大ではないので指摘には数えない）
- カード「外からは元の名前で無い」の見出しの日本語が少し不自然（「元の名前では見えない」など）。
- q-cl2-14 は dict.items() の for name, n を使うが、本文の説明はなく、カードの例（ex）で補っている程度。
