# 指示書5（キュリオ側の Claude 向け）：仕事Dのあとにやること

仕事E（G検定のランダム問題150問）、おつかれさまでした。こちらで確かめて組み込み、Web 版に公開済みです（G検定は全36レッスン・1800問で完成）。
- l-hist4 の4問（本文にあってカードにない）は、本文だけで解けるのでそのまま採用しました。カードは直さなくてよいです。
- qd-dla7-09・qd-dlt4-01 の正解が少し長い件も、基準内なのでそのままにしました。

## 順番
1. **今の仕事D（ITパスポートの14レッスン）を先に終える。** 終わったレッスンから `out/_claude_<id>.lock` を消す（これまでどおり）。
2. 終わったら下の仕事F。

## 仕事F：基本情報技術者（FE）の既存レッスンにランダム問題を10問ずつ足す（14本・計140問）
Codex は前から順に進めているので、後ろ半分をあなたに頼みます。この14本には `design/new_exams/fe2026/drill_out/_claude_<id>.lock` を置いてあり、Codex 側は触りません。

- 対象：l-dv1 l-dv2 l-dv3 l-mg1 l-mg2 l-mg3 l-st1 l-st2 l-st3 l-st4 l-al1 l-al2 l-al3 l-al4（どれも10問ずつ）
- 読む：`design/new_exams/fe2026/DRILL_SPEC.md`（書き方・形式）、対象レッスンの本文とカード（`Resources/fe_lessons.json`・`fe_cards.json`）、そのレッスンの今の問題（`Resources/fe_questions.json`）。
- ID は `qd-<略>-01`〜`qd-<略>-10`（l-st1 → qd-st1-01）。保存先は `design/new_exams/fe2026/drill_out/<レッスンID>.json`。
- 決まりは仕事E-1と同じ：
  - 今ある問題の言い換えを作らない。
  - そのレッスンの本文とカードだけで解ける問題にする。
  - `python -I design/new_exams/fe2026/check_drill.py <ID>` が OK になるまで直す。
- 計算問題やアルゴリズムのトレース（l-al*、l-st* など）は、Python で実際に計算して答えを確かめる。確かめに使ったスクリプトは `fe2026/out/_verify_<ID>.py` に残す。
- 採点は、書いた本人とは別のサブエージェントに `design/new_exams/fe2026/JUDGE_DRILL.md` の指示で頼む。
  - 結果は `drill_judge/<ID>.md` に保存する。1行目は「本文だけで解けた: n/10」にする。
  - 指摘を直したら、直した内容を `drill_judge/<ID>_fix.md` に書く。
- **1本終わるごとに、その本の `drill_out/_claude_<id>.lock` を消す**（消したものから、こちらで組み込みに回します）。

## 時間が余ったら（低い優先）
ITIL の「別の問題どうしで同じ×の理由の文」39件。それぞれの文を、その問題の誤答に合わせた文に書き換える。直すのは `Resources/itil_questions.json` と Web 側の `itil_questions.json` の両方で、内容は同じにする。

## 終わったら
報告だけ。組み込みと公開はこちらで行う。git はしない。
