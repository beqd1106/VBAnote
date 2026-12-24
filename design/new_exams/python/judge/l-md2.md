本文だけで解けた: 40/40
b-md2-11 | D | ヒントの「空行と終わりを区別できるのはなぜか」で正解が絞れる | 「1行を読んだとき、行末の記号がどう扱われるかを考えます」程度に弱める
b-md2-12 | D | ヒントの「区別できる必要・型は同じ」で None・'\n' が消え '' に決まる | 「読み終わりを表す値は何か、読んだ文字列と同じ型かを本文で確かめます」に弱める

確認メモ（指摘ではない）:
- 本文・カード・全問のコードを Python 3.9 で実行。出力・例外名（TypeError/ValueError/JSONDecodeError/AttributeError/FileNotFoundError）はすべて本文・正解・解説と一致。
- 対話モードの例（code = 'A-01' → code → print(code)）を py39 の -i で流し、'A-01' と A-01 を確認（本文・カード・q-md2-15 と一致）。
- 補足：'r' で開いたファイルに write すると実際の例外は io.UnsupportedOperation（OSError と ValueError の子）。b-md2-08 の誤答説明「例外になります」は断定していないので問題なし。
