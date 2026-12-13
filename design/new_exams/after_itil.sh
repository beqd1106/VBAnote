#!/bin/bash
# ITIL の autorun が終わったら、Python 基礎を最後まで流す（PC のスリープで止まらないよう短い間隔で確認）
cd "$(dirname "$0")"
until [ -f itil/autorun.log ] && grep -q "全部完了\|6回流しても残り" itil/autorun.log; do sleep 60; done
echo "ITIL 終了を確認 $(date)"
bash python/autorun.sh > python/autorun.log 2>&1
tail -3 python/autorun.log
