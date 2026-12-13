本文だけで解けた: 40/40

b-rs5-14 | A・E | ×の選択肢も複数値回答の特徴として成立する。[AWS公式](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-multivalue.html) | ×を「異常なIPを自動除外できない」など明確に誤った記述に変え、×の理由も修正する。

q-rs5-11 | C | 位置情報ルーティングだけでは所在国を確実に判定できない。[AWS公式](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-edns0.html) | 「確実に」を削り、DNSによる地域推定の用途を問う。本文とカードの「厳密」も修正する。

d-rs5-09 | C | デフォルトレコードでも実際の所在国を漏れなく判定できない。[AWS公式](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html) | 「対象外のすべての国」を「未指定地域や判別不能なIPからのDNSクエリ」に直す。

lesson.sections「Route 53の7つのルーティングポリシー」 | C | 重み0でも他の正の重みがすべて異常なら応答され得る。[AWS公式](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-weighted.html) | 重み0では通常配信されないが、ヘルスチェック時には例外があると追記する。カードも修正する。

lesson.sections「AWS Service QuotasとDR切り替えの備え」 | C | クォータにはリージョン単位だけでなくグローバルなものもある。[AWS公式](https://docs.aws.amazon.com/servicequotas/latest/userguide/reference_limits.html) | 「多くのクォータはリージョンごとだが、グローバルなものもある」と修正する。カードも同様に直す。