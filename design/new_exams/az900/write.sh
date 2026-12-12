#!/bin/bash
# 使い方: bash write.sh l-cc1 l-cc2 ...   （4本ずつ並行、out が既にあれば飛ばす）
cd "$(dirname "$0")"; export ROOT="$(cd ../../.. && pwd)"
run() {
  id=$1
  [ -s "out/$id.json" ] && { echo "skip $id"; return; }
  codex exec -s workspace-write --skip-git-repo-check -C "$ROOT" -o "out/_log_$id.md" \
    "design/new_exams/az900/SPEC.md を読み、その指示どおりにレッスン $id を1本書いて design/new_exams/az900/out/$id.json に保存してください。担当範囲は design/new_exams/az900/LESSONS.md の $id の行です。check.py が OK になるまで直してください。日本語で。" > "out/_run_$id.txt" 2>&1
  echo "done $id $(python -I check.py $id | head -1)"
}
export -f run
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'run {}'
