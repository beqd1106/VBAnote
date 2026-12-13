#!/bin/bash
# 使い方: bash design/new_exams/python/judge.sh l-bs1   （JUDGE=JUDGE_FINAL.md SUF=_final で最終確認）
# 1回目の採点は Agy（Gemini）、最終確認は Codex。別のAIの目を入れて、Codex の利用枠も節約する。ENGINE=codex/agy で上書き可。
cd "$(dirname "$0")/../../.."
id=$1; suf=${SUF:-}; J=${JUDGE:-JUDGE.md}
eng=${ENGINE:-$([ "$J" = "JUDGE.md" ] && echo agy || echo codex)}
req=design/new_exams/python/judge/req_$id$suf.md; out=design/new_exams/python/judge/$id$suf.md; log=design/new_exams/python/judge/log_$id$suf.txt
if [ "$eng" = agy ]; then
  { cat design/new_exams/python/$J; echo; echo "今回の lessonId: $id （ファイル design/new_exams/python/out/$id.json を読む）。ファイルを読む以外のツール（コマンド実行・書き込み）は使わず、最終回答として結果だけを出してください。前置きは書かず、1行目は「本文だけで解けた: N/40」で始めること。"; } > $req
  agy -p "$(cat $req)" --mode plan --add-dir "$(pwd)" > $out.tmp 2> $log
  # 前置きがあれば落とす。空なら Codex に切り替える
  python -I -c "import sys;s=open(sys.argv[1],encoding='utf-8',errors='replace').read();i=s.find('本文だけで解けた');open(sys.argv[1],'w',encoding='utf-8').write(s[i:] if i>=0 else '')" $out.tmp
  if [ -s $out.tmp ]; then mv $out.tmp $out; echo "[agy]" >> $log; else rm -f $out.tmp; eng=codex; echo "agy empty -> codex" >> $log; fi
fi
if [ "$eng" = codex ]; then
  { cat design/new_exams/python/$J; echo; echo "今回の lessonId: $id （ファイル design/new_exams/python/out/$id.json を読む。出力は書き込めないので、design/new_exams/python/judge/$id$suf.md に書く内容をそのまま最終回答として出す）"; } > $req
  codex exec -c model_reasoning_effort="high" -s read-only --skip-git-repo-check -C "$(pwd)" -o $out - < $req >> $log 2>&1
fi
echo "$id judged($eng): $(head -1 $out)"
