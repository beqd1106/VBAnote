#!/bin/bash
# Agy（Gemini）だけで最終確認をやり直す（Sonnet に回さない）。結果は judge/<id>_final2.md
cd "$(dirname "$0")/../../.."
one(){ id=$1; out=design/new_exams/saa/judge/${id}_final2.md; [ -s $out ] && { echo "$id skip"; return; }
  req=$({ cat design/new_exams/saa/JUDGE_FINAL.md; echo; echo "今回の lessonId: $id （ファイル design/new_exams/saa/out/$id.json を読む）。ファイルを読む以外のツール（コマンド実行・書き込み・検索）は一切使わず、最終回答として結果だけを出してください。前置きは書かず、1行目は「本文だけで解けた: N/40」で始めること。"; })
  for t in 1 2; do
    agy -p "$req" --mode plan --add-dir "$(pwd)" > $out.tmp 2>/dev/null
    python -I -c "import sys;s=open(sys.argv[1],encoding='utf-8',errors='replace').read();i=s.find('本文だけで解けた');open(sys.argv[1],'w',encoding='utf-8').write(s[i:] if i>=0 else '')" $out.tmp
    [ -s $out.tmp ] && { mv $out.tmp $out; break; }
  done; rm -f $out.tmp
  echo "$id: $(head -1 $out 2>/dev/null || echo 空)"; }
export -f one
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
