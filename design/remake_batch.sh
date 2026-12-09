#!/bin/sh
# 2026-12-09 説明が7枚以上続くレッスンをまとめて作り直す
cd "$(dirname "$0")/.."
for x in itp/l-cs2 itp/l-ss3 fe/l-cs3 itp/l-md1 aip/l-gen3 itp/l-te3 itp/l-sv2 itp/l-ss1 itp/l-sc2 itp/l-sb3 itp/l-pm2 itp/l-md2 g/l-law3 g/l-law2 g/l-imp3 g/l-dlt2 fe/l-cs2; do
  e=${x%/*}; l=${x#*/}
  if [ ! -f "design/cards_old/${e}_${l}_20261209.json" ]; then
    cp "design/cards_v1/$e/$l.json" "design/cards_old/${e}_${l}_20261209.json"
    rm -f "design/cards_v1/$e/$l.json" "design/card_judge/$e/$l.result.json"
  fi
  echo "=== $x $(date +%H:%M)"
  python -I design/remake_cards.py "$e" "$l"
done
echo ALLDONE
