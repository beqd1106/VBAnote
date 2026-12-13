#!/bin/bash
# Python基礎 を最後まで流す。Codex の利用枠が切れたら、戻る時刻まで待って、終わっていないレッスンだけ流し直す（最大6回）。
cd "$(dirname "$0")"
ALL="l-bs1 l-bs2 l-bs3 l-bs4 l-ct1 l-ct2 l-ct3 l-ct4 l-ct5 l-dt1 l-dt2 l-dt3 l-dt4 l-md1 l-md2 l-er1 l-er2 l-cl1 l-cl2 l-sl1 l-sl2 l-sl3 l-cs1"
for round in 1 2 3 4 5 6; do
  left=""; for id in $ALL; do [ -s judge/${id}_final.md ] || left="$left $id"; done
  [ -z "$left" ] && { echo "Python基礎 全部完了 $(date)"; exit 0; }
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
