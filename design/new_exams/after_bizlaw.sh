#!/bin/bash
# ビジ法3級が終わったら、SAA の追加2本を採点まで流す（済んだレッスンは飛ばされる）
cd "$(dirname "$0")"
until [ -f bizlaw/autorun.log ] && grep -q "全部完了\|6回流しても残り" bizlaw/autorun.log; do sleep 60; done
bash saa/autorun.sh > saa/autorun2.log 2>&1
tail -3 saa/autorun2.log
