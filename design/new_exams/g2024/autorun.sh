#!/bin/bash
# G検定の追加を最後まで流す。Codex の枠が切れたら戻るまで待って、終わっていないものだけ流し直す（最大8回）。
cd "$(dirname "$0")"
LES="l-hist4 l-ml4 l-ml5 l-dlb4 l-dlt4 l-dlt5 l-dla4 l-dla5 l-dla6 l-dla7 l-imp4 l-imp5 l-law4 l-law5 l-law6"
DR="l-hist1 l-hist2 l-hist3 l-ml1 l-ml2 l-ml3 l-dlb1 l-dlb2 l-dlb3 l-dlt1 l-dlt2 l-dlt3 l-dla1 l-dla2 l-dla3 l-imp1 l-imp2 l-imp3 l-law1 l-law2 l-law3"
for round in 1 2 3 4 5 6 7 8; do
  w=$(python -I ../../progress/codex_limits.py wait 2>/dev/null); [ "${w:-0}" -gt 0 ] && { echo "枠切れ ${w}秒待つ $(date)"; sleep $w; }
  left=""; for id in $LES; do { [ -s judge/${id}_final2.md ] || { grep -q "重大な指摘なし" judge/${id}_final.md 2>/dev/null && python -I check.py $id | head -1 | grep -q OK; }; } || left="$left $id"; done
  dleft=""; for id in $DR; do python -I check_drill.py $id 2>/dev/null | head -1 | grep -q "OK\|追加不要" && [ -s drill_judge/$id.md ] || dleft="$dleft $id"; done
  [ -z "$left$dleft" ] && { echo "G 全部完了 $(date)"; exit 0; }
  for id in $left; do [ -s out/$id.json ] || rm -f out/_run_$id.txt; done
  echo "round $round: レッスン:$left / ドリル:$dleft $(date)"
  [ -n "$left" ] && bash pipeline.sh $left >> pipeline.log 2>&1
  [ -n "$dleft" ] && bash drill_pipeline.sh $dleft >> drill_pipeline.log 2>&1
  sleep 300
done
echo "8回流しても残り: $left / $dleft"
