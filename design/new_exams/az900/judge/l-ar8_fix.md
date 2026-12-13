# l-ar8 修正記録

修正した指摘：9件。修正しなかった指摘：0件。

- b-ar8-08、q-ar8-14、q-ar8-15：認証要素の分類を答えとして示さず、分類を考えるヒントに変更。
- b-ar8-09、q-ar8-06：Windows Hello for Business の資格情報を使う条件を問題に明記。FIDO2 パスキーも Windows 上で PIN や生体情報を使えることを本文・カード・解説に反映。
- d-ar8-05、d-ar8-06、d-ar8-07、d-ar8-10：同じ分野の機能や条件と混同しやすい誤答に変更し、誤答理由と解説を整合。d-ar8-10 のヒントも修正。

確認根拠：[Microsoft Entra passkey on Windows](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows)、[Windows Hello for Business overview](https://learn.microsoft.com/en-us/windows/security/identity-protection/hello-for-business/hello-overview)。

検証：`check.py l-ar8` は OK。正解位置は各10問。
