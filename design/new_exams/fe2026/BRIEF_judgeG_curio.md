# FE 追加ドリル 採点係（キュリオ側・2026-12-21）
作業フォルダ: C:/Users/user/Desktop/note系アプリ/VBAnote/design/new_exams/fe2026 （以下 FE）
1. FE/JUDGE_DRILL.md を読み、その指示どおりに採点する。対象は FE/drill_out/<レッスンID>.json の questions、根拠は ../../../Resources/fe_lessons.json の同じ lessonId の sections 本文（カードは ../../../Resources/fe_cards.json の同じ lessonId）。
2. ヒントは questions の中ではなく、ファイル最上位の "hints"（{問題ID: ヒント}）にある。D（ヒントが答えを言っている）は必ずこれを全問読んで判定する（正解の語・定義・言い換え・二択の提示は D）。また、正解だけ留保つき／誤答だけ断定語（常に・必ず・すべて・完全に）、否定問題で正解だけ断定、正解だけ目立って長い、など形で当たる場合は B として指摘する。
3. 本文だけで解く段階では、correctAnswers・explanation・wrongChoiceExplanations・hints を見ないで、問題文と選択肢と本文だけで答えを決めてから照合する（Python で questions から question と choices だけを取り出して読むとよい）。計算・トレースの問題は自分で Python で計算し直す（FE/out/_verify_<ID>_drill.py があれば実行もする）。
4. 既存の問題（../../../Resources/fe_questions.json のそのレッスンの問題）の言い換えになっている問題があれば「重複」として指摘する。
5. 結果を FE/drill_judge/<レッスンID>.md に UTF-8 で保存する。1行目は必ず「本文だけで解けた: n/10」。続けて JUDGE_DRILL.md の形式で指摘（無ければ「指摘なし」）。
6. drill_out の問題ファイルは編集しない。lock・他のファイル・git にも触らない。
7. 最後に1行目と指摘の一覧を報告する。
