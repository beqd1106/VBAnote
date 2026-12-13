#!/bin/bash
# Agy の別の目の指摘（judge/<id>_agy.md）と Codex の最終確認の指摘（judge/<id>_final.md）をまとめて、Agy に直させる
cd "$(dirname "$0")/../../.."
one(){ id=$1; B=design/new_exams/az900; [ -f $B/judge/${id}_agyfix.done ] && return
  agy -p "あなたは資格学習アプリの教材の編集者です。$B/SPEC.md の書き方のルールを読んだうえで、$B/out/$id.json を直してください。直す内容は2つの確認結果です：$B/judge/${id}_agy.md と $B/judge/${id}_final.md（どちらも「問題ID | 種類 | 問題点 | 直し方」の表）。
守ること：
- 直すのは指摘された問題・カード・本文だけ。ID・問題数・各問題の正解の番号（correctAnswers）は変えない。選択肢を差し替えるときは正解の位置を動かさない。
- 誤答は、その分野の知識がないと迷う『もっともらしい別の正しくない選択肢』にする。場違い・極端・非常識な誤答は使わない。
- 誤答を変えたら、その選択肢の wrongChoiceExplanations（×の理由）も合わせて書き直す。×の理由とヒントには正解の語や値を書かない。
- 指摘が誤り・言い過ぎだと判断したものは直さなくてよい。
- JSON として壊さない（UTF-8、全体を保存）。コマンドは実行できないので、ファイルの読み書きだけで行う。
最後に、直した問題IDと直さなかった指摘とその理由を短く答えてください。" --mode accept-edits --add-dir "$(pwd)" > $B/judge/_agyfix_$id.txt 2>&1
  r=$(python -I $B/check.py $id 2>&1 | head -1); echo "$id agyfix: $r"; case "$r" in *OK*) touch $B/judge/${id}_agyfix.done;; esac; }
export -f one
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
