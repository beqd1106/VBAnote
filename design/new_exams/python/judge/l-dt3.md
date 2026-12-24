本文だけで解けた: 40/40
q-dt3-09 | E | 誤答0「7 2 5」の解説が実際の値と合わない（^は5で足し算ではない） | 解説を「| を要素数の足し算(7)にし、^を和集合の個数(5)と取り違えた結果」に直す
d-dt3-02 | E | 誤答2の解説が回りくどく、選択肢の「3 []」の意味と対応しにくい | 「in が常に False になると考え、dup が空のままだと思った結果」と簡潔にする

補足（確認した内容。指摘ではない）
- 本文の run なしコード例12本は py3.9 で実行し、本文の「text」出力と全て一致。
- 問題の run 付き20問は stdout が py3.9 の実際の結果と一致（q-dt3-03/04 は ValueError/TypeError を確認）。
- run なしの問題の主張も py3.9 で確認：(,)・{,}・set[]・{n for n % 7 in …}・x in not s は SyntaxError、{[1,2]}・{names} は TypeError、s[0] は TypeError、set.sort / tuple.sort は AttributeError、set(len(names)) は TypeError、list(set(..)).sort() は None、len(('売上'))=2 / len(tuple('売上'))=2 / len(('売上',))=1 / len(set('売上売上'))=2。
- 正解が1つに決まらない問題、言葉合わせで解ける問題、ヒントが答えを言っている問題、『Pythonチュートリアル』の写しの疑い、3.10以降の機能を正解にしている問題は見つからなかった。
