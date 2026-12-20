#!/bin/bash
# 基本情報技術者の追加を最後まで流す。Codex の枠が切れたら戻るまで待って、終わっていないものだけ流し直す（最大8回）。
cd "$(dirname "$0")"
LES="l-th7 l-th8 l-th9 l-th10 l-cs4 l-cs5 l-te6 l-te7 l-te8 l-se5 l-se6 l-dv4 l-dv5 l-mg4 l-mg5 l-st5 l-st6 l-st7 l-st8 l-al5 l-al6"
DR="l-th1 l-th2 l-th3 l-th4 l-th5 l-th6 l-cs1 l-cs2 l-cs3 l-te1 l-te2 l-te3 l-te4 l-te5 l-se1 l-se2 l-se3 l-se4 l-dv1 l-dv2 l-dv3 l-mg1 l-mg2 l-mg3 l-st1 l-st2 l-st3 l-st4 l-al1 l-al2 l-al4 l-al3"
for round in 1 2 3 4 5 6 7 8; do
  w=$(python -I ../../progress/codex_limits.py wait 2>/dev/null); [ "${w:-0}" -gt 0 ] && { echo "枠切れ ${w}秒待つ $(date)"; sleep $w; }
  left=""; for id in $LES; do { [ -s judge/${id}_final2.md ] || { grep -q "重大な指摘なし" judge/${id}_final.md 2>/dev/null && python -I check.py $id | head -1 | grep -q OK; }; } || left="$left $id"; done
  dleft=""; for id in $DR; do python -I check_drill.py $id 2>/dev/null | head -1 | grep -q "OK\|追加不要" && [ -s drill_judge/$id.md ] || dleft="$dleft $id"; done
  [ -z "$left$dleft" ] && { echo "fe 全部完了 $(date)"; exit 0; }
  for id in $left; do [ -s out/$id.json ] || rm -f out/_run_$id.txt; done
  echo "round $round: レッスン:$left / ドリル:$dleft $(date)"
  [ -n "$left" ] && bash pipeline.sh $left >> pipeline.log 2>&1
  [ -n "$dleft" ] && bash drill_pipeline.sh $dleft >> drill_pipeline.log 2>&1
  sleep 300
done
echo "8回流しても残り: $left / $dleft"
