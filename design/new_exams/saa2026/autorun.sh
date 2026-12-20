#!/bin/bash
# SAA-C03の追加を最後まで流す。Codex の枠が切れたら戻るまで待って、終わっていないものだけ流し直す（最大8回）。
cd "$(dirname "$0")"
LES="l-rs8 l-pf7"
DR="l-sc1 l-sc2 l-sc3 l-sc4 l-sc5 l-sc6 l-sc7 l-rs1 l-rs2 l-rs3 l-rs4 l-rs5 l-rs6 l-rs7 l-pf1 l-pf2 l-pf3 l-pf4 l-pf5 l-pf6 l-co1 l-co2 l-co3 l-co4 l-cs1"
for round in 1 2 3 4 5 6 7 8; do
  w=$(python -I ../../progress/codex_limits.py wait 2>/dev/null); [ "${w:-0}" -gt 0 ] && { echo "枠切れ ${w}秒待つ $(date)"; sleep $w; }
  left=""; for id in $LES; do { [ -s judge/${id}_final2.md ] || { grep -q "重大な指摘なし" judge/${id}_final.md 2>/dev/null && python -I check.py $id | head -1 | grep -q OK; }; } || left="$left $id"; done
  dleft=""; for id in $DR; do python -I check_drill.py $id 2>/dev/null | head -1 | grep -q "OK\|追加不要" && [ -s drill_judge/$id.md ] || dleft="$dleft $id"; done
  [ -z "$left$dleft" ] && { echo "SAA 全部完了 $(date)"; exit 0; }
  for id in $left; do [ -s out/$id.json ] || rm -f out/_run_$id.txt; done
  echo "round $round: レッスン:$left / ドリル:$dleft $(date)"
  [ -n "$left" ] && bash pipeline.sh $left >> pipeline.log 2>&1
  [ -n "$dleft" ] && bash drill_pipeline.sh $dleft >> drill_pipeline.log 2>&1
  sleep 300
done
echo "8回流しても残り: $left / $dleft"
