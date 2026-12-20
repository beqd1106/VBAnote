# 採点結果を受けて追加ドリルを直す（ITパスポート試験）
対象：`design/new_exams/itp2026/drill_out/<lessonId>.json`、採点結果：`design/new_exams/itp2026/drill_judge/<lessonId>.md`
まず `design/new_exams/itp2026/DRILL_SPEC.md` と `design/HINT_SPEC.md`（第2版ルール8〜13）を読み直す。
- 指摘は1件ずつ自分で確かめ、正しいものだけ直す。
- C（事実）を最優先。怪しければ選択肢ごと確かなものに替える。
- A・E・本文で解けない：必ず直す。本文に根拠がない問題は、本文で解ける別の問題に作り替える（本文は書き換えない）。
- D：ヒントは注目点だけにする。B：誤答を同じ分野のありそうな記述にし、長さ・具体性をそろえる。
- 問題IDと問題数は変えない。選択肢を入れ替えたら correctAnswers と ×の理由のキーも合わせる。
終わったら `python -I design/new_exams/itp2026/check_drill.py <lessonId>` が OK になることを確かめ、「<lessonId> 修正完了・直した件数」を1行で報告。
