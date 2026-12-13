# l-rs4 修正結果

採点指摘17件中、17件を修正、見送り0件。d-rs4-04のB・Dは1件として数えた。

- D：b-rs4-04・06・08・10・11・12・13、q-rs4-09・10、d-rs4-01・04・05のヒントを比較の軸に修正。
- B：b-rs4-15、q-rs4-11・12・13・15、d-rs4-04の選択肢と誤答理由を修正。d-rs4-04は他方式との区別がつくよう要件も補足。
- 追加修正：q-rs4-12・13・15のヒントも答えを示しすぎないよう修正。ELBのフェイルオープンとASGの猶予期間中の挙動について、本文・問題・カードを整合させた。
- 直さなかった指摘：なし。

根拠：AWS公式 [ALBヘルスチェック](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html)、[ASGの猶予期間](https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-check-grace-period.html)。
