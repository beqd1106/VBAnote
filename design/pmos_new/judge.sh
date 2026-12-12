#!/bin/bash
# 使い方: bash design/pmos_new/judge.sh l-ps1
cd "$(dirname "$0")/../.."
id=$1
{ cat design/pmos_new/${JUDGE:-JUDGE.md}; echo; echo "今回の lessonId: $id （ファイル design/pmos_new/out/$id.json を読む。出力は書き込めないので、design/pmos_new/judge/$id.md に書く内容をそのまま最終回答として出す）"; } > design/pmos_new/judge/req_$id.md
codex exec -s read-only --skip-git-repo-check -C "$(pwd)" -o design/pmos_new/judge/$id.md - < design/pmos_new/judge/req_$id.md > design/pmos_new/judge/log_$id.txt 2>&1
echo "$id judged: $(head -1 design/pmos_new/judge/$id.md)"
