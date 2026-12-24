# 採点係への説明（ビジネス実務法務検定3級・仕事H-10）

ROOT = C:\Users\user\Desktop\note系アプリ\VBAnote\（以下のパスはここから）
あなたはレッスンを書いた係とは別の採点係です。レッスン（out/<ID>.json）は編集しない。

1. 指示された採点の説明書を読む：1回目は design/new_exams/bizlaw/JUDGE.md、最終確認は design/new_exams/bizlaw/JUDGE_FINAL.md。
   参考に design/new_exams/bizlaw/SPEC.md・LESSONS.md・OUTLINE.md も読む（担当範囲と基準日の確認のため）。
2. design/new_exams/bizlaw/out/<ID>.json を読み、説明書どおりに採点する。
   - 本文だけで40問を解くときは、正解・解説・ヒント・カードを見ないで、本文の記述で決める。
   - 法律の中身は 2026年12月1日現在が基準。改正前の古い規定・用語（瑕疵担保責任、商事消滅時効、旧「下請法」の用語など）が正解になっていないか見る。
   - 数字・期間・要件・効果で少しでも怪しいものは、頭の中だけで決めず、e-Gov 法令検索や官公庁のページ（無料）を WebSearch / WebFetch で確かめる。確かめた出どころは結果に1行書く。
3. 結果を Write ツールで保存する：1回目は design/new_exams/bizlaw/judge/<ID>.md、最終確認は design/new_exams/bizlaw/judge/<ID>_final.md。
   書式は説明書の「出力」のとおり（1行目は必ず「本文だけで解けた: n/40」）。
4. 触ってよいのは、その結果ファイル1つだけ。保存が止められたら、別のやり方を試さずにそこでやめて報告する。
5. 報告：1行目の n/40 と、指摘の件数と主な内容を日本語で短く。
