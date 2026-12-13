#!/bin/bash
# Agy の利用枠が戻る時刻まで、壁時計で待ってから（PCのスリープで止まらないよう短い間隔で確認）、残りを書く
cd "$(dirname "$0")"
until [ $(date +%s) -ge $1 ]; do sleep 60; done
echo "再開 $(date)"
bash pma/agy_write.sh l-ex4 l-ex5 l-ex6 l-ex7 l-cs1 >> pma/agy_write.log 2>&1
bash itil/agy_write.sh l-tm1 l-tm2 l-tm3 l-tm4 l-tm5 l-dm1 l-lc1 l-lc2 l-vs1 l-vs2 l-vs3 l-vs4 l-vs5 l-vs6 l-vs7 l-vs8 l-fl1 l-fl2 l-cs1 >> itil/agy_write.log 2>&1
echo "終了 $(date)"; grep -h "agy-write" pma/agy_write.log itil/agy_write.log | tail -24
