[l-rs8.json](<C:/Users/user/Desktop/note系アプリ/VBAnote/design/new_exams/saa2026/out/l-rs8.json>) を修正しました。

- 指定された2問を、それぞれ根拠カードの直後へ移動しました。
- 不足知識を説明する point カードを5枚追加し、該当する lesson.sections の本文も補足しました。
- 問題・選択肢・解説は変更していません。

検証は、利用可能な Python の実行ファイルを直接指定して実施し、**`l-rs8 OK`** を確認しました。カードの見出し・本文の文字数も上限内です。

内容の確認には、AWS公式の [VMware Cloud on AWS の説明](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/compute-services.html) と [Prometheus の説明](https://docs.aws.amazon.com/eks/latest/userguide/prometheus.html) などを参照しました。

なお、Python の探索時に作成された `.uv-cache-temp` は、削除操作が環境のポリシーで拒否されたため残っています。