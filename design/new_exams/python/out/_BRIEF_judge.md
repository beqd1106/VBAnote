# 採点係への説明（Python 3 エンジニア認定基礎試験・仕事H-9）

ROOT = C:\Users\user\Desktop\note系アプリ\VBAnote\（以下のパスはここから）
あなたはレッスンを書いた係とは別の採点係です。レッスン（out/<ID>.json）は編集しない。

1. 指示された採点の説明書を読む：1回目は design/new_exams/python/JUDGE.md、最終確認は design/new_exams/python/JUDGE_FINAL.md。
   参考に design/new_exams/python/SPEC.md・LESSONS.md も読んでよい（担当範囲の確認のため）。
2. design/new_exams/python/out/<ID>.json を読み、説明書どおりに採点する。
   - 本文だけで40問を解くときは、正解・解説・ヒント・カードを見ないで、本文の記述で決める。
   - コードの動きは頭の中だけで決めない。本文・カードのコード例や問題のコードを、Python 3.9（C:\Users\user\AppData\Roaming\uv\python\cpython-3.9-windows-x86_64-none\python.exe）で実際に動かして確かめる（特に run の付かない本文・カードのコード例と、対話モードの例）。そのための一時ファイルは scratchpad などに、名前に <ID> を入れて作る（out/ と judge/ には作らない）。
3. 結果を Write ツールで保存する：1回目は design/new_exams/python/judge/<ID>.md、最終確認は design/new_exams/python/judge/<ID>_final.md。
   書式は説明書の「出力」のとおり（1行目は必ず「本文だけで解けた: n/40」）。
4. 触ってよいのは、その結果ファイル1つだけ。保存が止められたら、別のやり方を試さずにそこでやめて報告する。
5. 報告：1行目の n/40 と、指摘の件数と主な内容を日本語で短く。
   - 対話モードの例（>>> や _）は、py39 に -i を付け、標準入力からコードを流すと再現できる（例：printf "3+4\n_*2\n" | <py39> -i -q）。
