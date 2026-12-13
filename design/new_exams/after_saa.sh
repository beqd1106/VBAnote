#!/bin/bash
# SAA の自動実行（autorun.sh）が終わるのを待ってから、PMA → ITIL の採点・修正・最終確認を流す
cd "$(dirname "$0")"
until grep -q "SAA 全部完了\|6回流しても残り" saa/autorun.log; do sleep 120; done
echo "SAA 終了を確認 $(date)"
bash pma/autorun.sh > pma/autorun.log 2>&1; tail -3 pma/autorun.log
bash itil/autorun.sh > itil/autorun.log 2>&1; tail -3 itil/autorun.log
