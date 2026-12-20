#!/bin/bash
cd "$(dirname "$0")"
printf '%s\n' g2024:l-hist4 g2024:l-ml4 g2024:l-law5 g2024:l-dla4 g2024:l-law6 g2024:l-imp4 g2024:l-law4 g2024:l-dla5 g2024:l-dla7 g2024:l-dlt4 g2024:l-dlt5 | xargs -P 3 -I{} bash -c 'x={}; bash fix_tails.sh ${x%%:*} ${x##*:}'
