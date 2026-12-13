# l-pf5 修正記録

- 指摘18件のうち、修正18件、見送り0件。
- B：b-pf5-10、13、15、q-pf5-01、02、08、12、13、15、d-pf5-01、02、03、04、06、07、08、10の17件。問題文や選択肢を見直し、接続形態、経路、容量、DNSの方向や役割を比較できるようにした。必要に応じて条件、解説、誤答理由、ヒントも整合させた。
- C：q-pf5-03の1件。ピアリングする対象を中央と両端の各VPCと明記し、推移的な中継の制約を解説した。
- 見送った指摘：なし。
- 公式資料確認：[VPCピアリングの制約](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html)、[VPCから社内へのDNS転送](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-forwarding-outbound-queries.html)。
- 検証：`python -I design/new_exams/saa/check.py l-pf5` 相当のコマンドを実行し、OK。問題数40問、正解位置は各10問。
