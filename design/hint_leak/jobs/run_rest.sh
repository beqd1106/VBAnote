#!/bin/bash
cd "$(dirname "$0")"
mapfile -t J < <(tr -d '\r' < jobs.txt)
i=0
for j in "${J[@]}"; do
  [ -s "out_$j.md" ] && continue
  codex exec -s read-only --skip-git-repo-check -o "out_$j.md" - < "req_$j.md" > "log_$j.txt" 2>&1 &
  i=$((i+1))
  if (( i % 4 == 0 )); then wait; fi
done
wait
echo "done $(ls out_*.md 2>/dev/null | wc -l)/${#J[@]}"
grep -l "usage limit" log_*.txt 2>/dev/null | head
