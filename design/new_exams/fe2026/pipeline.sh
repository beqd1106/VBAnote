#!/bin/bash
# 使い方: bash pipeline.sh l-xx1 l-xx2 ...  （執筆→機械チェック→採点→修正→最終確認、4本並行）
# check.py はこちらで実行し、NG の内容を渡して直させる（最大3回）。
cd "$(dirname "$0")"; export ROOT="$(cd ../../.. && pwd)"
repair() {  # $1=id $2=段階名
  id=$1
  for t in 1 2 3; do
    res=$(python -I check.py $id 2>&1)
    echo "$res" | head -1 | grep -q OK && return 0
    bash "$ROOT/design/new_exams/fe2026/ai_codex.sh" write "out/_repairlog_$id.md" \
      "design/new_exams/fe2026/SPEC.md を読み直し、レッスン $id（design/new_exams/fe2026/out/$id.json）の機械チェックの指摘をすべて直してください。check.py はこちらで実行した結果です。問題ID・問題数・正解位置の偏りなしは保つこと。日本語で。
指摘：
$res" > "out/_repair_${id}_$2_$t.txt" 2>&1
  done
  python -I check.py $id | head -1 | grep -q OK
}
one() {
  id=$1; cd "$ROOT/design/new_exams/fe2026"
  # キュリオ側の Claude が書いている間は触らない（書き終えたら向こうが _claude_<id>.lock を消す）
  [ -e "out/_claude_$id.lock" ] && { echo "$id キュリオ側が担当中"; return; }
  if [ ! -s "out/$id.json" ]; then
    bash "$ROOT/design/new_exams/fe2026/ai_codex.sh" write "out/_log_$id.md" \
      "design/new_exams/fe2026/SPEC.md を読み、その指示どおりにレッスン $id を1本書いて design/new_exams/fe2026/out/$id.json に保存してください。担当範囲は design/new_exams/fe2026/LESSONS.md の $id の行、公式シラバスは design/new_exams/fe2026/src/syllabus.txt。分量が多くても途中でやめず、必ず最後まで書き切ってファイルを保存すること（スクリプトで節ごと・問題ごとに分けて組み立ててよい）。日本語で。" > "out/_run_$id.txt" 2>&1
  fi
  [ -s "out/$id.json" ] || { echo "$id WRITE_NG（ファイルなし）"; return; }
  repair $id write || { echo "$id WRITE_NG"; return; }
  [ -s judge/$id.md ] || bash judge.sh $id
  if [ ! -s judge/${id}_fix.md ]; then
    bash "$ROOT/design/new_exams/fe2026/ai_codex.sh" write "judge/_fixlog_$id.md" \
      "design/new_exams/fe2026/FIX.md を読み、その指示どおりにレッスン $id を直してください。日本語で。" > "judge/_fixrun_$id.txt" 2>&1
  fi
  repair $id fix || { echo "$id FIX_NG"; return; }
  [ -s judge/${id}_final.md ] || JUDGE=JUDGE_FINAL.md SUF=_final bash judge.sh $id >/dev/null
  [ -s judge/${id}_final.md ] || { echo "$id FINAL_NG"; return; }
  # 最終確認で指摘があったか機械チェックが NG なら、もう一度直して確かめる（_final2）
  if ! grep -q "重大な指摘なし" judge/${id}_final.md || ! python -I check.py $id | head -1 | grep -q OK; then
    if [ ! -s judge/${id}_final_fix.md ]; then
      bash "$ROOT/design/new_exams/fe2026/ai_codex.sh" write "judge/${id}_final_fix.md" \
        "design/new_exams/fe2026/FIX.md を読み、その指示どおりにレッスン $id を直してください。ただし採点結果は design/new_exams/fe2026/judge/${id}_final.md を使う。あわせて python -I design/new_exams/fe2026/check.py $id の指摘もすべて直す（解説が短いものは、×の理由の文を貼り足さず、その問題に固有の根拠を書いて60字以上にする）。日本語で。" > "judge/_finalfixrun_$id.txt" 2>&1
    fi
    repair $id final || { echo "$id FINALFIX_NG"; return; }
    [ -s judge/${id}_final2.md ] || JUDGE=JUDGE_FINAL.md SUF=_final2 bash judge.sh $id >/dev/null
  fi
  echo "$id final: $(head -1 judge/${id}_final.md 2>/dev/null) / $(head -3 judge/${id}_final2.md 2>/dev/null | tr '\n' ' ')"
}
export -f one repair
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
