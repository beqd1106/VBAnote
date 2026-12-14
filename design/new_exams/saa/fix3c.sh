#!/bin/bash
# fix3.sh の Claude(Sonnet) 版（2026-12-15・Agy 枠切れのため）。済み（_fix3.md がある）は飛ばす。
cd "$(dirname "$0")/../../.."
one(){ id=$1; J=design/new_exams/saa/judge; [ -s $J/${id}_fix3.md ] && { echo "$id skip"; return; }
  [ -f $J/_before_fix3_$id.json ] || cp design/new_exams/saa/out/$id.json $J/_before_fix3_$id.json
  claude -p "design/new_exams/saa/FIX3.md を読み、その指示どおりにレッスン $id を直してください。日本語で。指摘ファイルは $J/${id}_final2.md。途中まで直してある場合があるので、今のJSONを読んで残りを直すこと。直したら python -I design/new_exams/saa/check.py $id で確かめ、エラーが出たら直す。git の操作はしない。最後に $J/${id}_fix3.md を必ず書く。" \
    --model sonnet --permission-mode acceptEdits \
    --allowedTools "Read,Write,Edit,Glob,Grep,Bash(python -I:*)" < /dev/null > $J/_fix3crun_$id.txt 2>&1
  echo "$id: $(python -I design/new_exams/saa/check.py $id 2>&1 | head -3 | tr '\n' ' ')"; }
export -f one
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
