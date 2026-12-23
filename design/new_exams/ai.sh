#!/bin/bash
# Codex を呼ぶ代わりに使う共通の入口（2026-12-14）。Codex の利用枠が切れているときは Claude（Sonnet）で代わりに動かす。
#   bash ai.sh write <ログの出力先> "<指示>"    … ファイルを書き換えてよい作業（執筆・修正）
#   bash ai.sh read  <結果の出力先> "<指示>"    … 読むだけの作業（採点）。最終回答を結果の出力先に書く
#   指示を標準入力で渡すときは "<指示>" の代わりに - を書く
# どちらで動いたかは標準エラーに [codex] / [claude] と出す。AI_ENGINE=codex|claude で固定もできる。
set -u
mode=$1; out=$(realpath -m "$2"); prompt=$3
[ "$prompt" = "-" ] && prompt=$(cat)
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
eng=${AI_ENGINE:-}
if [ -z "$eng" ]; then
  w=$(python -I "$ROOT/design/progress/codex_limits.py" wait 2>/dev/null)
  if [ "${w:-0}" -gt 0 ]; then eng=claude; else eng=codex; fi
fi
cd "$ROOT"
if [ "$eng" = codex ]; then
  echo "[codex]" >&2
  rm -f "$out"   # 前回の結果が残っていると、失敗しても成功に見えるため
  if [ "$mode" = write ]; then
    codex exec -c model_reasoning_effort="high" -s workspace-write --skip-git-repo-check -C "$ROOT" -o "$out" "$prompt"
  else
    codex exec -c model_reasoning_effort="high" -s read-only --skip-git-repo-check -C "$ROOT" -o "$out" "$prompt"
  fi
  rc=$?
  # 実行中に枠切れになったら Claude でやり直す
  if [ $rc -ne 0 ] || grep -q "usage limit" "$out" 2>/dev/null || [ ! -s "$out" ]; then eng=claude; else exit $rc; fi
fi
echo "[claude]" >&2
for try in 1 2 3; do
if [ "$mode" = write ]; then
  claude -p "$prompt

（作業場所は $ROOT。ファイルの読み書きと、確認のための python -I の実行だけを使う。git の操作はしない。終わったら何をしたかを日本語で短く書く）" \
    --model sonnet --permission-mode acceptEdits \
    --allowedTools "Read,Write,Edit,Glob,Grep,Bash(python -I:*),Bash(python3 -I:*)" < /dev/null > "$out"
else
  claude -p "$prompt

（作業場所は $ROOT。ファイルを読むだけで、書き込み・コマンド実行はしない。最終回答として結果だけを出す）" \
    --model sonnet --allowedTools "Read,Glob,Grep" < /dev/null > "$out"
fi
  [ -s "$out" ] && exit 0
  echo "[claude] 結果が空（${try}回目）。少し待ってやり直す" >&2; sleep $((try * 120))
done
exit 1
