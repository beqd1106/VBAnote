#!/bin/bash
# SAA-C03の追加作業は Codex だけで動かす（Sonnet を使いすぎないため）。枠切れなら失敗で返し、あとで流し直す。
set -u
mode=$1; out=$(realpath -m "$2"); prompt=$3
[ "$prompt" = "-" ] && prompt=$(cat)
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; cd "$ROOT"
sb=$([ "$mode" = write ] && echo workspace-write || echo read-only)
codex exec -c model_reasoning_effort="high" -s $sb --skip-git-repo-check -C "$ROOT" -o "$out" "$prompt"
rc=$?
grep -q "usage limit" "$out" 2>/dev/null && { echo "[codex] 枠切れ" >&2; rm -f "$out"; exit 9; }
exit $rc
