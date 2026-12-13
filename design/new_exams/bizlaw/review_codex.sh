#!/bin/bash
# Codex の枠が戻ったら、ビジ法3級の設計（OUTLINE・LESSONS・SPEC）の法律の正しさを見てもらう
cd "$(dirname "$0")/../../.."
until [ $(date +%s) -gt $1 ]; do sleep 60; done
for t in 1 2 3; do
  codex exec -c model_reasoning_effort="high" -s read-only --skip-git-repo-check -C "$PWD" -o design/new_exams/bizlaw/design_review_codex.md \
  "design/new_exams/bizlaw/OUTLINE.md・LESSONS.md・SPEC.md を読み、ビジネス実務法務検定3級の学習アプリの設計として、法律の内容の誤り・古い情報・抜けを厳しく指摘してください。基準は2026年12月1日現在成立している法律です（民法改正後の契約不適合責任・消滅時効5年/10年・法定利率3%と3年ごとの見直し・成年18歳・配偶者居住権・取適法（2026年1月施行、旧下請法）・フリーランス法・公益通報者保護法の改正・労働関係法の最近の改正・会社法など）。指摘は「場所｜問題｜直し方」の表で、重要なものから最大20件。正しいところは書かなくてよい。日本語で。" && grep -q "|" design/new_exams/bizlaw/design_review_codex.md && break
  sleep 600
done
echo "レビュー完了 $(date)"
