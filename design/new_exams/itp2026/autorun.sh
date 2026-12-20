#!/bin/bash
# ITパスポートの追加を最後まで流す。Codex の枠が切れたら戻るまで待って、終わっていないものだけ流し直す（最大8回）。
cd "$(dirname "$0")"
LES="l-sc4 l-sc5 l-sc6 l-sc7 l-sc8 l-sb4 l-sb5 l-sb6 l-sb7 l-sb8 l-ss4 l-md4 l-sv4 l-tb4 l-tb5 l-tb6 l-cs4 l-cs5 l-te4 l-te5 l-te6 l-te8"
DR="l-sc1 l-sc2 l-sc3 l-sb1 l-sb2 l-sb3 l-ss1 l-ss2 l-ss3 l-md1 l-md2 l-md3 l-pm1 l-pm2 l-pm3 l-sv1 l-sv2 l-sv3 l-tb1 l-tb2 l-tb3 l-cs1 l-cs2 l-cs3 l-te1 l-te2 l-te3"
for round in 1 2 3 4 5 6 7 8; do
  w=$(python -I ../../progress/codex_limits.py wait 2>/dev/null); [ "${w:-0}" -gt 0 ] && { echo "枠切れ ${w}秒待つ $(date)"; sleep $w; }
  left=""; for id in $LES; do { [ -s judge/${id}_final2.md ] || { grep -q "重大な指摘なし" judge/${id}_final.md 2>/dev/null && python -I check.py $id | head -1 | grep -q OK; }; } || left="$left $id"; done
  dleft=""; for id in $DR; do python -I check_drill.py $id 2>/dev/null | head -1 | grep -q "OK\|追加不要" && [ -s drill_judge/$id.md ] || dleft="$dleft $id"; done
  [ -z "$left$dleft" ] && { echo "itp 全部完了 $(date)"; exit 0; }
  for id in $left; do [ -s out/$id.json ] || rm -f out/_run_$id.txt; done
  echo "round $round: レッスン:$left / ドリル:$dleft $(date)"
  [ -n "$left" ] && bash pipeline.sh $left >> pipeline.log 2>&1
  [ -n "$dleft" ] && bash drill_pipeline.sh $dleft >> drill_pipeline.log 2>&1
  sleep 300
done
echo "8回流しても残り: $left / $dleft"
