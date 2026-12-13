#!/bin/bash
# Agy が ITIL を書き終えたら、SAA の追加2本（セキュリティ）を書く
cd "$(dirname "$0")"
until grep -q "^終了" agy_resume.log 2>/dev/null; do sleep 60; done
bash saa/agy_write.sh l-sc6 l-sc7 >> saa/agy_write.log 2>&1
tail -2 saa/agy_write.log
