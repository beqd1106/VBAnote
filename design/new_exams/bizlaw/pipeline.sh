#!/bin/bash
# 使い方: bash pipeline.sh l-th5 l-th6 ...  （執筆→採点→修正→最終確認→必要なら再修正、4本並行）
cd "$(dirname "$0")"; export ROOT="$(cd ../../.. && pwd)"
one() {
  id=$1; cd "$ROOT/design/new_exams/bizlaw"
  if [ ! -s "out/$id.json" ]; then
    codex exec -c model_reasoning_effort="high" -s workspace-write --skip-git-repo-check -C "$ROOT" -o "out/_log_$id.md" \
      "design/new_exams/bizlaw/SPEC.md を読み、その指示どおりにレッスン $id を1本書いて design/new_exams/bizlaw/out/$id.json に保存してください。担当範囲は design/new_exams/bizlaw/LESSONS.md の $id の行です。check.py が OK になるまで直してください。分量が多くても途中でやめず、必ず最後まで書き切ってファイルを保存すること（Pythonスクリプトで節ごと・問題ごとに分けて組み立ててよい）。日本語で。" > "out/_run_$id.txt" 2>&1
  fi
  python -I check.py $id | head -1 | grep -q OK || { echo "$id WRITE_NG"; return; }
  [ -s judge/$id.md ] || bash judge.sh $id
  if [ ! -s judge/${id}_fix.md ]; then
    codex exec -c model_reasoning_effort="high" -s workspace-write --skip-git-repo-check -C "$ROOT" -o "judge/_fixlog_$id.md" \
      "design/new_exams/bizlaw/FIX.md を読み、その指示どおりにレッスン $id を直してください。日本語で。" > "judge/_fixrun_$id.txt" 2>&1
  fi
  [ -s judge/${id}_final.md ] || JUDGE=JUDGE_FINAL.md SUF=_final bash judge.sh $id >/dev/null
  echo "$id final: $(head -1 judge/${id}_final.md 2>/dev/null)"
}
export -f one
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
