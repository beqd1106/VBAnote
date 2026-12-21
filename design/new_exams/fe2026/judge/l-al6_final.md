本文だけで解けた: 40/40

b-al6-04 | C | 本文はXSS対策を一律の文字エスケープと断定している | 出力先に応じた処理が必要とする（[OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)）

b-al6-09 | C | 本文と解説はマスキングを復元できない方法に限定している | 復元可能な方法もあるとし、この事例では元の値を渡さない方法を選ぶ

b-al6-13 | C | 解説とカードは暗号化すれば盗まれても読めないと断定している | 攻撃者が復号権限や鍵を得た場合は読まれ得ると補足する

q-al6-09 | C | 本文はOpenID Connectにアクセス範囲を絞る仕組みがないと断定している | OIDCでもスコープで要求する情報を指定できるとする（[OpenID公式仕様](https://openid.net/specs/openid-connect-core-1_0.html#ScopeClaims)）