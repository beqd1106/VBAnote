#!/bin/bash
# SG を最後まで流す。Codex の利用枠が切れたら、戻る時刻まで待って、終わっていないレッスンだけ流し直す（最大6回）。
cd "$(dirname "$0")"
ALL="l-th1 l-th2 l-th3 l-mg1 l-mg2 l-mg3 l-mg4 l-mg5 l-mg6 l-ct1 l-ct2 l-ct3 l-ct4 l-ct5 l-ct6 l-ct7 l-lw1 l-lw2 l-lw3 l-gv1 l-gv2 l-gv3 l-gv4 l-gv5 l-gv6 l-op1 l-op2 l-op3 l-op4 l-op5 l-op6"
for round in $(seq 1 24); do
  grep -l "hit your\|out of usage" judge/*_final.md judge/l-??[0-9].md 2>/dev/null | xargs -r rm -f
  left=""; for id in $ALL; do [ -s judge/${id}_final.md ] || left="$left $id"; done
  [ -z "$left" ] && { echo "SG 全部完了 $(date)"; exit 0; }
  # Codex の枠が切れていても ai.sh が Claude で代わりに動かすので、待たずに流す
  # 書きかけ（json なし）の実行ログは消して書き直させる
  for id in $left; do [ -s out/$id.json ] || rm -f out/_run_$id.txt; done
  echo "round $round: 流し直し:$left $(date)"
  bash pipeline.sh $left >> pipeline_retry.log 2>&1
  sleep 900
done
echo "24回流しても残り:$left"
