#!/bin/bash
# Python 基礎の autorun が終わったら、ビジ法3級を最後まで流す
cd "$(dirname "$0")"
until [ -f python/autorun.log ] && grep -q "全部完了\|6回流しても残り" python/autorun.log; do sleep 60; done
echo "Python 終了を確認 $(date)"
bash bizlaw/autorun.sh > bizlaw/autorun.log 2>&1
tail -3 bizlaw/autorun.log
