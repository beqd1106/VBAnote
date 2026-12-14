#!/bin/bash
# 最終採点の指摘を Agy で直す（2026-12-14）。済み（_fix2.md がある）は飛ばす。
cd "$(dirname "$0")/../../.."
one(){ id=$1; [ -s design/new_exams/saa/judge/${id}_fix2.md ] && { echo "$id skip"; return; }
  cp design/new_exams/saa/out/$id.json design/new_exams/saa/judge/_before_fix2_$id.json
  agy -p "design/new_exams/saa/FIX2.md を読み、その指示どおりにレッスン $id を直してください。日本語で。シェル・python・grep などのコマンドは一切使わないこと（使うと止まります）。JSON内の検索もファイルを読んで自分で行い、ファイルの読み書きだけで作業すること。" \
    --mode accept-edits --add-dir "$(pwd)" > design/new_exams/saa/judge/_fix2run_$id.txt 2>&1
  echo "$id: $(python -I design/new_exams/saa/check.py $id 2>&1 | head -3 | tr '\n' ' ')"; }
export -f one
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
