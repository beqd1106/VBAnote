本文だけで解けた: 40/40

l-se6 | C | FIDOは常に生体認証やPINを要するわけではない（[W3C](https://www.w3.org/TR/webauthn-3/)）。 | 本文とカードに、本人確認を伴わない方式もあると明記する。

l-se6 | C | IdPの停止だけでは既存セッションが残る場合がある（[Microsoft](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)）。 | 本文に、各サービスのセッション失効も必要な場合があると明記する。

q-se6-04 | C | IdPの乗っ取りで全サービスに被害が及ぶとは限らない。 | 正解選択肢と本文を「複数のサービスに被害が及ぶおそれがある」に直す。