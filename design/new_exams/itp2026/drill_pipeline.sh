#!/bin/bash
# 使い方: bash drill_pipeline.sh l-hist3 l-imp1 ...  （執筆→機械チェック→採点(Agy、空ならCodex)→修正、3本並行）
cd "$(dirname "$0")"; export ROOT="$(cd ../../.. && pwd)"
export AI="$ROOT/design/new_exams/itp2026/ai_codex.sh"
repair() {
  id=$1
  for t in 1 2 3; do
    res=$(python -I check_drill.py $id 2>&1)
    echo "$res" | head -1 | grep -q "OK\|追加不要" && return 0
    bash "$AI" write "drill_out/_repairlog_$id.md" "design/new_exams/itp2026/DRILL_SPEC.md を読み直し、design/new_exams/itp2026/drill_out/$id.json の機械チェックの指摘をすべて直してください。問題IDと問題数は保つこと。日本語で。
指摘：
$res" > "drill_out/_repair_${id}_$2_$t.txt" 2>&1
  done
  python -I check_drill.py $id | head -1 | grep -q OK
}
one() {
  id=$1; cd "$ROOT/design/new_exams/itp2026"
  n=$(python -I -c "import json;L={l['id']:l for l in json.load(open('../../../Resources/itp_lessons.json',encoding='utf-8'))};print(max(0,20-len(L['$id'].get('drillQuizIds') or [])))")
  [ "$n" = 0 ] && { echo "$id 追加不要"; return; }
  [ -e "drill_out/_claude_$id.lock" ] && { echo "$id キュリオ側が担当中"; return; }
  # まず Gemini（Agy）に書いてもらい、書けなかったら Codex で書く（Codex の枠を節約）
  if [ ! -s "drill_out/$id.json" ]; then
    (cd "$ROOT" && agy -p "design/new_exams/itp2026/DRILL_SPEC.md を読み、その指示どおりに、レッスン $id の追加ドリル問題を $n 問（qd-${id#l-}-01 〜 qd-${id#l-}-$(printf %02d $n)）書いて design/new_exams/itp2026/drill_out/$id.json に保存してください。コマンドは実行できないので、ファイルの読み書きだけで、形式・問題数・正解位置の偏りなしを自分で数えて満たすこと。途中でやめず最後まで書き切ること。日本語で。" --mode accept-edits --add-dir "$ROOT" > "design/new_exams/itp2026/drill_out/_agy_$id.txt" 2>&1)
    python -I -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" "drill_out/$id.json" 2>/dev/null && echo "$id [agy]" || rm -f "drill_out/$id.json"
  fi
  if [ ! -s "drill_out/$id.json" ]; then
    bash "$AI" write "drill_out/_log_$id.md" "design/new_exams/itp2026/DRILL_SPEC.md を読み、その指示どおりに、レッスン $id の追加ドリル問題を $n 問（qd-${id#l-}-01 〜 qd-${id#l-}-$(printf %02d $n)）書いて design/new_exams/itp2026/drill_out/$id.json に保存してください。途中でやめず最後まで書き切ること。日本語で。" > "drill_out/_run_$id.txt" 2>&1
  fi
  [ -s "drill_out/$id.json" ] || { echo "$id WRITE_NG"; return; }
  repair $id write || { echo "$id WRITE_NG(check)"; return; }
  if [ ! -s drill_judge/$id.md ]; then
    req=drill_judge/req_$id.md
    { cat JUDGE_DRILL.md; echo; echo "今回の lessonId: $id 。ファイルを読む以外のツールは使わず、最終回答として結果だけを出す。前置きは書かず、1行目は「本文だけで解けた」で始めること。"; } > $req
    (cd "$ROOT" && agy -p "$(cat design/new_exams/itp2026/$req)" --mode plan --add-dir "$ROOT" > design/new_exams/itp2026/drill_judge/$id.tmp 2>/dev/null)
    python -I -c "import sys;s=open(sys.argv[1],encoding='utf-8',errors='replace').read();i=s.find('本文だけで解けた');open(sys.argv[1],'w',encoding='utf-8').write(s[i:] if i>=0 else '')" drill_judge/$id.tmp
    if [ -s drill_judge/$id.tmp ]; then mv drill_judge/$id.tmp drill_judge/$id.md; else rm -f drill_judge/$id.tmp; (cd "$ROOT" && bash "$AI" read design/new_exams/itp2026/drill_judge/$id.md - < design/new_exams/itp2026/$req >/dev/null 2>&1); fi
  fi
  if [ -s drill_judge/$id.md ] && [ ! -s drill_judge/${id}_fix.md ] && ! grep -q "^指摘なし" drill_judge/$id.md; then
    bash "$AI" write "drill_judge/${id}_fix.md" "design/new_exams/itp2026/FIX_DRILL.md を読み、その指示どおりにレッスン $id の追加ドリルを直してください。日本語で。" > "drill_judge/_fixrun_$id.txt" 2>&1
  fi
  repair $id fix || { echo "$id FIX_NG"; return; }
  echo "$id done: $(head -1 drill_judge/$id.md 2>/dev/null)"
}
export -f one repair
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
