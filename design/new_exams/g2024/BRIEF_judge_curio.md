# G検定 追加ドリルの採点係（キュリオ側・2026-12-21）
作業フォルダ: C:/Users/user/Desktop/note系アプリ/VBAnote/design/new_exams/g2024 （以下 G）
1. G/JUDGE_DRILL.md を読み、その指示どおりに採点する。対象は G/drill_out/<レッスンID>.json の questions、根拠は ../../../Resources/g_lessons.json の同じ lessonId の sections 本文（カードは ../../../Resources/g_cards.json の同じ lessonId）。
2. ヒントは questions の中ではなく、ファイル最上位の "hints"（{問題ID: ヒント}）にある。D（ヒントが答えを言っている）は必ずこれを読んで判定する。また「常に」「必ず」「完全に」など断定語が正解（または否定問題の正解）だけにあって形で当たる場合は B として指摘する。
3. 本文だけで解く段階では、correctAnswers・explanation・wrongChoiceExplanations・hints を見ないで、問題文と選択肢と本文だけで答えを決めてから照合する（Python で questions から question と choices だけを取り出して読むとよい）。
4. 結果を G/drill_judge/<レッスンID>.md に UTF-8 で保存する。1行目は必ず「本文だけで解けた: n/10」。続けて JUDGE_DRILL.md の形式で指摘（無ければ「指摘なし」）。
5. drill_out の問題ファイルは編集しない。他のファイル・git にも触らない。
6. 最後に1行目と指摘の件数を報告する。
