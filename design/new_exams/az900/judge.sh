#!/bin/bash
# 使い方: bash design/new_exams/az900/judge.sh l-ps1   （JUDGE=JUDGE_FINAL.md SUF=_final で最終確認）
cd "$(dirname "$0")/../../.."
id=$1; suf=${SUF:-}
{ cat design/new_exams/az900/${JUDGE:-JUDGE.md}; echo; echo "今回の lessonId: $id （ファイル design/new_exams/az900/out/$id.json を読む。出力は書き込めないので、design/new_exams/az900/judge/$id$suf.md に書く内容をそのまま最終回答として出す）"; } > design/new_exams/az900/judge/req_$id$suf.md
codex exec -c model_reasoning_effort="high" -s read-only --skip-git-repo-check -C "$(pwd)" -o design/new_exams/az900/judge/$id$suf.md - < design/new_exams/az900/judge/req_$id$suf.md > design/new_exams/az900/judge/log_$id$suf.txt 2>&1
echo "$id judged: $(head -1 design/new_exams/az900/judge/$id$suf.md)"
