#!/bin/bash
# 使い方: bash fix_tails.sh <dir> <lessonId> … ×の理由が同じ節で終わっている問題を Gemini（Agy）で書き直す。だめなら Codex。
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"; D=$1; id=$2; f=$D/out/$id.json
[ -s $f ] || f=$D/drill_out/$id.json
chk=check.py; [[ $f == *drill_out* ]] && chk=check_drill.py
for t in 1 2 3 4 5 6 7 8; do
  res=$(python -I $D/$chk $id 2>&1 | grep "×の理由が同じ節" | head -n 10)
  [ -z "$res" ] && { echo "$D $id OK"; exit 0; }
  P="design/new_exams/$f の問題のうち、下に挙げたものの wrongChoiceExplanations（×の選択肢ごとの理由）だけを書き直してください。今は各理由の後半が同じ節（例：「〜ますが、装置に入る信号と出る信号の表現を比べます。」）になっていて、選択肢ごとの違いが伝わりません。
直し方：それぞれの×の選択肢について、『その選択肢の語が本当は何か（1文）＋なぜこの問題の答えにならないか（その選択肢に固有の理由）』を書く。理由どうしで同じ節・同じ言い回しを使わない。問題文を「」で引用して当てはめるだけの文にしない。1つの理由は25〜90字。事実は公式資料・シラバスどおりで、正確さ最優先。question・choices・correctAnswers・explanation・他のキーと他の問題は一切変えない。JSON の形を壊さない。日本語で。
対象：
$res"
  if [ $t -lt 8 ] && ! grep -q "quota reached\|RESOURCE_EXHAUSTED" "$D/_tailfix_$id.txt" 2>/dev/null; then
    (cd "$ROOT" && timeout 1500 agy -p "$P ファイルの読み書きだけで行い、最後まで書き切ること。" --mode accept-edits --add-dir "$ROOT" > "design/new_exams/$D/_tailfix_$id.txt" 2>&1)
  else
    (cd "$ROOT" && bash design/new_exams/$D/ai_codex.sh write "design/new_exams/$D/_tailfix_$id.md" "$P" > /dev/null 2>&1)
  fi
  python -I -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" $f || { echo "$D $id JSON壊れ"; exit 1; }
done
python -I $D/$chk $id | head -1
