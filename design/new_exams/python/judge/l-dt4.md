本文だけで解けた: 40/40
b-dt4-06 | D | ヒントが「回したとき出てくるものが並ぶ」と、キーだと実質示している | 「sorted に辞書を渡した結果は、何の一覧と同じ並びの材料になるか」程度にぼかす

確認メモ（指摘ではない）:
- 本文・カードのコード例11個を Python 3.9 で実行し、本文の出力表示と全て一致。対話モードの例（リストを含むタプルのキーで TypeError: unhashable type: 'list'）も再現。
- run 付き問題のコード29問を実行し、正解の選択肢と一致（例外問題 b-dt4-03・q-dt4-02・d-dt4-08 も該当の例外）。d-dt4-09 は4案とも実行し、list(stock) のみ {'note': 3} で完走、他は RuntimeError／KeyError。
- b-dt4-08・d-dt4-02 の誤答の例外名（ValueError・TypeError・SyntaxError）も実行で確認。
