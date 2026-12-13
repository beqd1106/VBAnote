#!/bin/bash
# PMA を最後まで流す。Codex の利用枠が切れたら、戻る時刻まで待って、終わっていないレッスンだけ流し直す（最大6回）。
cd "$(dirname "$0")"
ALL="l-ov1 l-ov2 l-ov3 l-gl1 l-gl2 l-pl1 l-pl2 l-pl3 l-pl4 l-pl5 l-pl6 l-pl7 l-ex1 l-ex2 l-ex3 l-ex4 l-ex5 l-ex6 l-ex7 l-cs1"
for round in 1 2 3 4 5 6; do
  left=""; for id in $ALL; do [ -s judge/${id}_final.md ] || left="$left $id"; done
  [ -z "$left" ] && { echo "PMA 全部完了 $(date)"; exit 0; }
  # 枠が切れていたら戻るまで待つ（Codex の最新記録の resets_at）
  wait=$(python -I ../../progress/codex_limits.py wait)
  if [ "${wait:-0}" -gt 0 ]; then echo "round $round: 利用枠切れ。${wait}秒待つ $(date)"; sleep $wait; fi
  # 書きかけ（json なし）の実行ログは消して書き直させる
  for id in $left; do [ -s out/$id.json ] || rm -f out/_run_$id.txt; done
  echo "round $round: 流し直し:$left $(date)"
  bash pipeline.sh $left >> pipeline_retry.log 2>&1
  sleep 120
done
echo "6回流しても残り:$left"
