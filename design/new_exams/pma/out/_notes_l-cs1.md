# l-cs1 作成メモ

- `lesson.domain` は4領域（overview / goal / plan / exec）の末尾である `"exec"` を設定しました（`az900/out/l-cs1.json` が末尾領域 `"mgmt"` を使っている構成に準拠）。問題ごとの `domain` は本来の領域（overview: 6問、goal: 5問、plan: 15問、exec: 14問）を割り当てています。
- コマンド実行不可の環境のため、`check.py` の全条件（ID順・本文文字数・禁止記号・正解位置分布・選択肢長・末尾括弧・×の理由キー・ヒント文字数・カード文字数と基礎15問網羅・glossary件数）をファイル読み直しと目視カウントで確認済みです。可能であれば仕上げに `python -I design/new_exams/pma/check.py l-cs1` で最終確認をお願いします（他レッスンの問題文との重複チェックを含む）。
- NPMO 独自の定義や様式は断定せず、PMBOK・ISO 21500 と共通する一般的なプロジェクトマネジメントの知識および `Resources/pmos_lessons.json` の用語表記にそろえています。
