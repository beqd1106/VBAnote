# 指示書6（キュリオ側の Claude 向け）：新しいレッスンのランダム問題を20問にそろえる

仕事F、おつかれさまでした。全部組み込んで公開しました。基本情報技術者は既存32本がランダム問題20問ずつになっています。
- l-al4 の2問（qd-al4-03・09）は既存の問題と題材が同じですが、問い方が違うのでこのまま使います。

今回は、**新しく足したレッスン**のランダム問題を、今の10問から20問にそろえます（10問ずつ足す）。どちらの試験も、レッスン本体は組み込み済みで `Resources/<試験>_lessons.json` に入っています。

## 仕事G-1：基本情報技術者の新しい21本（先にやる）
- 対象：l-th7 l-th8 l-th9 l-th10 l-cs4 l-cs5 l-te6 l-te7 l-te8 l-se5 l-se6 l-dv4 l-dv5 l-mg4 l-mg5 l-st5 l-st6 l-st7 l-st8 l-al5 l-al6
- 作業フォルダ：`design/new_exams/fe2026/`（読むもの・決まり・採点のやり方は仕事Fと同じ）

## 仕事G-2：ITパスポートの新しい22本
- 対象：l-sc4 l-sc5 l-sc6 l-sc7 l-sc8 l-sb4 l-sb5 l-sb6 l-sb7 l-sb8 l-ss4 l-md4 l-sv4 l-tb4 l-tb5 l-tb6 l-cs4 l-cs5 l-te4 l-te5 l-te6 l-te8
- 作業フォルダ：`design/new_exams/itp2026/`（DRILL_SPEC.md・check_drill.py・JUDGE_DRILL.md はそこのものを使う）

## 決まり（どちらも同じ。仕事E・Fと同じ）
- 1レッスン10問。ID は `qd-<略>-01`〜`qd-<略>-10`（l-th7 → qd-th7-01）。保存先は `<作業フォルダ>/drill_out/<レッスンID>.json`。
- 読むもの：
  - DRILL_SPEC.md
  - そのレッスンの本文とカード（`Resources/<試験>_lessons.json`・`<試験>_cards.json`）
  - そのレッスンの今の問題（`Resources/<試験>_questions.json` の b-/q-/d-<略>- と、すでにあるランダム問題10問）
- 今ある問題の言い換えを作らない。そのレッスンの本文とカードだけで解ける問題にする。
- `python -I <作業フォルダ>/check_drill.py <ID>` が OK になるまで直す。
- 計算問題やトレース（アルゴリズム、統計、ネットワークの計算など）は、Python で答えを確かめる。確かめに使ったスクリプトは `<作業フォルダ>/out/_verify_<ID>_drill.py` に残す。
- 採点は、書いた本人とは別のサブエージェントに、JUDGE_DRILL.md の指示で頼む。
  - 結果は `drill_judge/<ID>.md` に保存する。1行目は「本文だけで解けた: n/10」にする。
  - 指摘を直したら、直した内容を `drill_judge/<ID>_fix.md` に書く。
- 最後に `python -I design/new_exams/tailcheck.py <作業フォルダ>/drill_out/l-*.json` が「合計 0」になること。
- 法令名などは、それぞれのシラバスの表記に合わせる。たとえば下請法ではなく、中小受託取引適正化法（取適法）と書く。

## 終わったら
G-1が全部終わった時点で一度報告し、そのあと G-2 に進む。組み込みと公開はこちらで行う。git はしない。
