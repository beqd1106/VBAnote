本文だけで解けた: 40/40

重大な指摘なし

確認メモ（参考）:
- 本文・カードのコード例と、問題40問のコードを Python 3.9 で実際に実行し、本文・正解・解説の記述と出力がすべて一致することを確認した（対話モードの >>> code / print(code) の例も -i で再現して一致）。
- 追加で確認した事実: json.loads(ファイル) は TypeError、json に read は無い、単一引用符の JSON は JSONDecodeError、閉じたファイルへの write は ValueError、'r' で開いて write すると io.UnsupportedOperation、'r' でファイルが無いと FileNotFoundError、'rb' の read() は bytes。いずれも記述どおり。
- A（正解が複数）・C（事実の誤り）・F（教材の写し）・E（解説と正解の矛盾）・X（見た目だけで当たる）に当たるものは見つからなかった。
