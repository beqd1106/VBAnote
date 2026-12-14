#!/bin/bash
# ITIL を最後まで流す。Codex の利用枠が切れたら、戻る時刻まで待って、終わっていないレッスンだけ流し直す（最大6回）。
cd "$(dirname "$0")"
ALL="l-tm1 l-tm2 l-tm3 l-tm4 l-tm5 l-dm1 l-lc1 l-lc2 l-vs1 l-vs2 l-vs3 l-vs4 l-vs5 l-vs6 l-vs7 l-vs8 l-fl1 l-fl2 l-cs1"
for round in 1 2 3 4 5 6; do
  left=""; for id in $ALL; do [ -s judge/${id}_final.md ] || left="$left $id"; done
  [ -z "$left" ] && { echo "ITIL 全部完了 $(date)"; exit 0; }
  # Codex の枠が切れていても ai.sh が Claude で代わりに動かすので、待たずに流す
  # 書きかけ（json なし）の実行ログは消して書き直させる
  for id in $left; do [ -s out/$id.json ] || rm -f out/_run_$id.txt; done
  echo "round $round: 流し直し:$left $(date)"
  bash pipeline.sh $left >> pipeline_retry.log 2>&1
  sleep 900
done
echo "6回流しても残り:$left"
