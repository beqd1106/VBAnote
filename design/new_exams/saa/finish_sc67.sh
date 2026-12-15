#!/bin/bash
# l-sc6・l-sc7 の仕上げ（2026-12-16）：sc6 の修正 → 最終採点（Gemini）→ 指摘の修正（Claude Sonnet）→ 機械チェック
cd "$(dirname "$0")/../../.."; S=design/new_exams/saa; J=$S/judge
if [ ! -s $J/l-sc6_fix.md ]; then
  bash design/new_exams/ai.sh write $J/_fixlog_l-sc6.md "design/new_exams/saa/FIX.md を読み、その指示どおりにレッスン l-sc6 を直してください。日本語で。" > $J/_fixrun_l-sc6.txt 2>&1
fi
for id in l-sc6 l-sc7; do python -I $S/check.py $id | head -1; done
for id in l-sc6 l-sc7; do ENGINE=agy JUDGE=JUDGE_FINAL.md SUF=_final bash $S/judge.sh $id & done; wait
for id in l-sc6 l-sc7; do
  [ -s $J/${id}_final.md ] || { echo "$id final judge empty"; continue; }
  [ -f $J/_before_fix3_$id.json ] || cp $S/out/$id.json $J/_before_fix3_$id.json
  claude -p "design/new_exams/saa/FIX3.md を読み、その指示どおりにレッスン $id を直してください。日本語で。指摘ファイルは $J/${id}_final.md（FIX3.md の _final2.md の代わり）。直したら python -I design/new_exams/saa/check.py $id で確かめ、エラーが出たら直す。git の操作はしない。最後に $J/${id}_fix3.md を必ず書く。" \
    --model sonnet --permission-mode acceptEdits --allowedTools "Read,Write,Edit,Glob,Grep,Bash(python -I:*)" < /dev/null > $J/_fix3crun_$id.txt 2>&1 &
done; wait
for id in l-sc6 l-sc7; do echo "$id: $(python -I $S/check.py $id 2>&1 | head -2 | tr '\n' ' ') final=$(head -1 $J/${id}_final.md 2>/dev/null) fix3=$( [ -s $J/${id}_fix3.md ] && echo yes || echo no)"; done
