#!/bin/bash
# Agy（Gemini）による別の目の最終確認。judge/<id>_agy.md に出す
cd "$(dirname "$0")/../../.."
one(){ id=$1; out=design/new_exams/az900/judge/${id}_agy.md; [ -s $out ] && return
  { cat design/new_exams/az900/JUDGE_FINAL.md; echo; echo "今回の lessonId: $id （ファイル design/new_exams/az900/out/$id.json を読む）。ファイルを読む以外のツールは使わず、最終回答として結果だけを出す。前置きなし、1行目は「本文だけで解けた: N/40」。"; } > design/new_exams/az900/judge/req_${id}_agy.md
  agy -p "$(cat design/new_exams/az900/judge/req_${id}_agy.md)" --mode plan --add-dir "$(pwd)" > $out.tmp 2> design/new_exams/az900/judge/log_${id}_agy.txt
  python -I -c "import sys;s=open(sys.argv[1],encoding='utf-8',errors='replace').read();i=s.find('本文だけで解けた');open(sys.argv[1],'w',encoding='utf-8').write(s[i:] if i>=0 else '')" $out.tmp
  [ -s $out.tmp ] && mv $out.tmp $out || rm -f $out.tmp
  echo "$id agy: $(head -1 $out 2>/dev/null) / 指摘 $(grep -c '|' $out 2>/dev/null)"; }
export -f one
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
