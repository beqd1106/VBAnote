本文だけで解けた: 40/40
q-ct3-07 | E（軽微） | 誤答「3 []」の×の理由の文が意味不明（二重に取り違えた、の部分） | 「元の長さを数えたうえ、stocks も空になると誤解した結果です」等に書き直す
b-ct3-03 | E（軽微） | 誤答2の×の理由が回りくどく、何が誤りか読み取りにくい | 「return の後ろの文は実行されず、関数は最後まで続きません」と簡潔にする

確認メモ（指摘ではない）：
- 本文・カード・問題のコードを Python 3.9 で実行して確認。本文の出力例（show_total・with_tax・first_over・greet・docstring・local/global・discount/reset・double/apply_all）、対話モード例（do_nothing の無表示と print の None、UnboundLocalError のメッセージ「local variable 'stock' referenced before assignment」）、card の例、選択肢の動き（area[3,4]・area*24・area(3) は TypeError、global counter = 0 と counter = global counter は SyntaxError、calc・stop は None、check_stock.__doc__ は None、today の == は True）はすべて記述・正解と一致。
- 40問とも、本文の記述だけで正解が1つに決まる。A・C・D・F に当たるものは見当たらない。
