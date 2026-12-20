#!/bin/bash
# Codex の枠が戻るまで待ってから、×の理由の直しを流す
cd "$(dirname "$0")"
w=$(python -I ../progress/codex_limits.py wait 2>/dev/null); [ "${w:-0}" -gt 0 ] && sleep $((w+120))
bash fix_tails_all.sh
for d in g2024 saa2026 itp2026 fe2026; do python -I $d/check.py 2>&1 | grep -v "^  -" | grep NG; done
echo "おわり $(date)"
cd g2024 && python -I integrate.py --write | tail -n 1
