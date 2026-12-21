# G検定 追加ドリル（10問）を書く：サブエージェント向け（キュリオ側・2026-12-21）
作業フォルダ: C:/Users/user/Desktop/note系アプリ/VBAnote/design/new_exams/g2024 （以下 G）。リポジトリ根 ROOT = G/../../..

## 読む（この順）
1. ROOT/design/new_exams/HANDOFF4_curio_claude.md の「仕事E-1」
2. G/DRILL_SPEC.md（形式・きまり。いちばん大事）
3. ROOT/Resources/g_lessons.json の担当レッスン（title・sections 本文）と ROOT/Resources/g_cards.json の担当レッスンのカード
4. ROOT/Resources/g_questions.json のうち担当レッスンの basicQuizIds・quizIds・drillQuizIds の問題（同じことを同じ形で聞かない。言い換えだけの問題も不可）
5. ROOT/design/HINT_SPEC.md（第2版ルール8〜13）、ROOT/design/leak_audit/prompt_head.md（型A〜Dを作らない）
6. G/src/syllabus.txt の該当項目

## 書く
- 10問、ID は qd-<略>-01〜10。G/drill_out/<レッスンID>.json に {"lessonId":…,"questions":[…],"hints":{…}} の形で、Python で UTF-8 で書く。
- 書けた分ずつ保存する（利用制限で止まっても続きから書けるように）。始める前に G/drill_out/<レッスンID>.json があれば、その続きから。
- すべて、そのレッスンの本文だけで解け、カードだけでも解けること。本文にない知識で正解が決まる問題は作らない。
- 正解位置 0〜3 を 2〜3問ずつに散らす。「適切でないもの」は2問まで。difficulty は 2〜3。
- ×の理由は選択肢ごとに「その語が本当は何か＋なぜこの問題の答えにならないか（その選択肢に固有の理由）」。理由どうしで同じ節・言い回しを使わない（check_drill が NG にする）。正解の語を書かない。
- 事実は定説だけ。自信のない人名・年・数値を正解の決め手にしない。

## 仕上げ
- G で `python -I check_drill.py <レッスンID>` が OK になるまで直す。
- 触ってよいのは G/drill_out/<レッスンID>.json（と必要なら G/drill_out/_parts_<レッスンID>/）だけ。Resources・他のファイル・git には触らない。採点ファイル（drill_judge/）は書かない（別の係が書く）。
- 最後に「ID／check_drill の結果／正解位置の分布／迷った点」を3行で報告。
