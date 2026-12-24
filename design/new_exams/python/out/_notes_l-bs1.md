# l-bs1 確認メモ

- 「前のレッスンの文法と組み合わせた問題を3問以上」は、l-bs1 が最初のレッスンで前のレッスンが無いため満たしていない。代わりに、後のレッスンの文法（for とリスト：q-bs1-12、文字列の + と int()：q-bs1-04・q-bs1-05・d-bs1-06、type()：q-bs1-10）をコードの中で少しだけ使い、問うのは本レッスンの範囲（字下げ・sys.argv の要素が文字列であること・動的型付け）に限った。
- 字下げの誤り（q-bs1-09）は IndentationError だが、runner.py は文法エラーを一律「例外: SyntaxError」と出すため、run.stdout は "例外: SyntaxError"、choice: false、syntaxErrorOK: true にした。解説では「IndentationError（SyntaxError の一種）」と書いている。
- sys.argv は check の実行環境では runner のものになるため、問題・本文では sys.argv = [...] をコード内で設定して「python ○○ と実行したときと同じ状態」を作る形にした。-c のとき '-c'、引数なし起動で ['']、python - で '-' は Python 3.9 で実際に確かめた。
- 対話モードの _ の流れ（q-bs1-06・q-bs1-07・d-bs1-02、本文・カードの例）は、Python 3.9 に python -i で標準入力から流して実際の表示を確かめた。
- Python 3.13 からの新しい対話モード（自動の字下げ・exit を括弧なしで受け付ける等）は 3.9 と違う。b-bs1-13 の×の理由とカードには「Python 3.9 では」と条件を付けた。
- 補完は Readline が使える環境（Linux・macOS など）で起動時に有効、と条件付きで書いた（Windows の標準コンソールでは Tab 補完が効かない場合がある）。
