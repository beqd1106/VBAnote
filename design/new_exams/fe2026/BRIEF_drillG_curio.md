# FE 追加ドリル（10問）を書く：サブエージェント向け（キュリオ側・2026-12-22・仕事G）
作業フォルダ: C:/Users/user/Desktop/note系アプリ/VBAnote/design/new_exams/fe2026 （以下 FE）。リポジトリ根 ROOT = FE/../../..

## 読む（この順）
1. ROOT/design/new_exams/HANDOFF6_curio_claude.md の「仕事G-1」と「決まり」
2. FE/DRILL_SPEC.md（形式・きまり。いちばん大事）
3. ROOT/Resources/fe_lessons.json の担当レッスン（title・sections 本文）と ROOT/Resources/fe_cards.json の担当レッスンのカード
4. ROOT/Resources/fe_questions.json のうち担当レッスンの問題（lessons の basicQuizIds・quizIds・drillQuizIds）。同じことを同じ形で聞かない。言い換えだけの問題も不可
5. ROOT/design/HINT_SPEC.md（第2版ルール8〜13）、ROOT/design/leak_audit/prompt_head.md（型A〜Dを作らない）
6. FE/src/syllabus.txt の該当項目

## 書く
- 10問、ID は qd-<略>-01〜10（l-st1 → qd-st1-01）。FE/drill_out/<レッスンID>.json に DRILL_SPEC.md の形で、Python で UTF-8 で書く。
- 書けた分ずつ保存する（利用制限で止まっても続きから書けるように）。始める前に FE/drill_out/<レッスンID>.json や FE/drill_out/_parts_<レッスンID>/ があれば、その続きから。FE/drill_out/_agy_<ID>.txt は別AIの失敗跡なので使わない・触らない。
- すべて、そのレッスンの本文だけで解け、カードだけでも解けること。本文にない知識で正解が決まる問題は作らない。
- 正解位置 0〜3 を 2〜3問ずつに散らす。「適切でないもの」は2問まで。
- ×の理由は選択肢ごとに「その語・値が本当は何か＋なぜこの問題の答えにならないか（その選択肢に固有の理由）」。理由どうしで同じ節・言い回しを使わない（check_drill が NG にする）。正解の語を書かない。選択肢番号に触れない。
- **形で当たらないこと**：正解だけ留保つき（「〜ことがある」「とは限らない」）で誤答が断定（常に・必ず・すべて・完全に）、正解だけ長い、正解だけ問題文の言葉を使う、を作らない。
- **ヒント（ファイル最上位の "hints"）は観点だけ**。正解の語・定義・正解の言い換え、二択の形（「AかBか」）を書かない。
- 計算・アルゴリズムのトレース・論理演算・確率などの問題は、Python で実際に計算して答えを確かめ、確かめに使ったスクリプトを FE/out/_verify_<レッスンID>_drill.py に残す（全問の答えを assert する形）。
- 事実は IPA シラバス・定説だけ。自信のない数値・年を決め手にしない。

## 仕上げ
- FE で `python -I check_drill.py <レッスンID>` が OK になるまで直す（_verify があれば実行して全部通ること）。
- 触ってよいのは FE/drill_out/<レッスンID>.json・FE/drill_out/_parts_<レッスンID>/・FE/out/_verify_<レッスンID>_drill.py だけ。Resources・他のファイル・lock・git には触らない。採点ファイル（drill_judge/）は書かない（別の係が書く）。
- 最後に「ID／check_drill の結果／正解位置の分布／迷った点」を3行で報告。

## 仕事G で足すこと
- 対象は新しく足したレッスンで、今あるランダム問題は10問（drillQuizIds）。それと b-/q-/d- の問題を全部読み、言い換えを作らない。
- 法令名などはシラバスの表記に合わせる（例：下請法ではなく中小受託取引適正化法（取適法））。
- 本文にない用語を誤答に使うときは、本文の知識だけで誤りと分かるものに限る。
- 仕上げに `python -I ../tailcheck.py drill_out/<レッスンID>.json` が合計 0 であることも確かめる。
