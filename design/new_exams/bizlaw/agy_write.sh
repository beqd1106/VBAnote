#!/bin/bash
# Codex の枠切れ中に、Agy（Gemini）でレッスンを書く。書いたら check.py で確かめる（コマンドはこちらで実行）
cd "$(dirname "$0")/../../.."
one(){ id=$1; [ -s design/new_exams/bizlaw/out/$id.json ] && return
  agy -p "design/new_exams/bizlaw/SPEC.md を読み、その指示どおりにレッスン $id を1本書いて design/new_exams/bizlaw/out/$id.json に保存してください。担当範囲は design/new_exams/bizlaw/LESSONS.md の $id の行、出題範囲は design/new_exams/bizlaw/OUTLINE.md。コマンドの実行はできないので、ファイルの読み書きだけで、SPEC.md の形式・問題数・選択肢の正解位置の偏りなしなどの条件を自分で数えて満たすこと。分量が多くても途中でやめず、最後まで書き切って保存すること。日本語で。" \
    --mode accept-edits --add-dir "$(pwd)" > design/new_exams/bizlaw/out/_run_$id.txt 2>&1
  echo "$id agy-write: $(python -I design/new_exams/bizlaw/check.py $id 2>&1 | head -3 | tr '\n' ' ')"; }
export -f one
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
