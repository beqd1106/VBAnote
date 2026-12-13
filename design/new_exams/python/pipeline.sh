#!/bin/bash
# 使い方: bash pipeline.sh l-bs1 l-bs2 ...  （執筆→機械チェック（コードを実際に実行）→採点→修正→最終確認、4本並行）
# Codex のサンドボックスでは Python が動かないことがあるので、check.py はこちらで実行し、NG の内容を渡して直させる（最大3回）。
cd "$(dirname "$0")"; export ROOT="$(cd ../../.. && pwd)"
repair() {  # $1=id $2=段階名
  id=$1
  for t in 1 2 3; do
    res=$(python -I check.py $id 2>&1)
    echo "$res" | head -1 | grep -q OK && return 0
    codex exec -c model_reasoning_effort="high" -s workspace-write --skip-git-repo-check -C "$ROOT" -o "out/_repairlog_$id.md" \
      "design/new_exams/python/SPEC.md を読み直し、レッスン $id（design/new_exams/python/out/$id.json）の機械チェックの指摘をすべて直してください。check.py はこちらで Python を使って実際にコードを実行した結果です（実行結果の値は正しいので、run.stdout・正解の選択肢・解説・本文の説明を実際の結果に合わせるか、コードを直してください）。問題ID・問題数・正解位置の偏りなしは保つこと。日本語で。
指摘：
$res" > "out/_repair_${id}_$2_$t.txt" 2>&1
  done
  python -I check.py $id | head -1 | grep -q OK
}
one() {
  id=$1; cd "$ROOT/design/new_exams/python"
  if [ ! -s "out/$id.json" ]; then
    codex exec -c model_reasoning_effort="high" -s workspace-write --skip-git-repo-check -C "$ROOT" -o "out/_log_$id.md" \
      "design/new_exams/python/SPEC.md を読み、その指示どおりにレッスン $id を1本書いて design/new_exams/python/out/$id.json に保存してください。担当範囲は design/new_exams/python/LESSONS.md の $id の行、出題範囲と方針は design/new_exams/python/OUTLINE.md。分量が多くても途中でやめず、必ず最後まで書き切ってファイルを保存すること（スクリプトで節ごと・問題ごとに分けて組み立ててよい）。日本語で。" > "out/_run_$id.txt" 2>&1
  fi
  [ -s "out/$id.json" ] || { echo "$id WRITE_NG（ファイルなし）"; return; }
  repair $id write || { echo "$id WRITE_NG"; return; }
  [ -s judge/$id.md ] || bash judge.sh $id
  if [ ! -s judge/${id}_fix.md ]; then
    codex exec -c model_reasoning_effort="high" -s workspace-write --skip-git-repo-check -C "$ROOT" -o "judge/_fixlog_$id.md" \
      "design/new_exams/python/FIX.md を読み、その指示どおりにレッスン $id を直してください。日本語で。" > "judge/_fixrun_$id.txt" 2>&1
  fi
  repair $id fix || { echo "$id FIX_NG"; return; }
  [ -s judge/${id}_final.md ] || JUDGE=JUDGE_FINAL.md SUF=_final bash judge.sh $id >/dev/null
  echo "$id final: $(head -1 judge/${id}_final.md 2>/dev/null)"
}
export -f one repair
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
