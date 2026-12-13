#!/bin/bash
cd "$(dirname "$0")/../.."
for id in $(python -I -c "import json;print(' '.join(json.load(open('design/fe_new/xfix_targets.json'))))"); do
 ( ids=$(python -I -c "import json;print(', '.join(json.load(open('design/fe_new/xfix_targets.json'))['$id']))")
   codex exec -c model_reasoning_effort="high" -s workspace-write --skip-git-repo-check -C "$(pwd)" -o design/fe_new/judge/_xfixlog_$id.md "design/fe_new/XFIX.md を読み、その手順で design/fe_new/out/$id.json の次の問題の×の理由を直してください：$ids 。日本語で。" > design/fe_new/judge/_xfixrun_$id.txt 2>&1
   echo "$id $(python -I design/fe_new/check.py $id | head -1)" ) &
done; wait
