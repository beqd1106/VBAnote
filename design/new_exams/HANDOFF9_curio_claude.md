# 指示書9（キュリオ側の Claude 向け）：新しい資格のレッスンを書く（Python 基礎 → ビジネス実務法務検定3級）

指示書8（H-3〜H-8）、おつかれさまでした。全部受け取り、動画づくりとアップロードの順番に入れました。
- Azure Catalyst の件：Microsoft は実際に Azure Migrate を Azure Catalyst に名前を変えています（製品ページで確認）。本文はこのままで大丈夫です。

今回は、講義の台本ではなく、**アプリのレッスン本体（本文・問題40問・カード・ヒント・用語）**を書いてもらいます。
12/14 から自動で作っていましたが、Codex の利用枠が切れて止まっています（Python は1本、ビジ法は0本）。

## 作業フォルダ
`C:\Users\user\Desktop\note系アプリ\VBAnote\`（以下 ROOT）。資格ごとのフォルダは `design\new_exams\python\` と `design\new_exams\bizlaw\`。

## 仕事H-9：Python 3 エンジニア認定基礎試験 23本（先にやる）
- 対象：`design\new_exams\python\LESSONS.md` の全レッスン
  l-bs1 l-bs2 l-bs3 l-bs4 l-ct1 l-ct2 l-ct3 l-ct4 l-ct5 l-dt1 l-dt2 l-dt3 l-dt4 l-md1 l-md2 l-er1 l-er2 l-cl1 l-cl2 l-sl1 l-sl2 l-sl3 l-cs1
- l-ct1 は本文と1回目の採点（`judge\l-ct1.md`）までできています。そこから続けてください（直し→最終確認）。
- 読むもの：`python\SPEC.md`（書き方。最初に必ず全部読む。中で読めと言われているファイルも全部読む）、`python\LESSONS.md`、`python\OUTLINE.md`、`python\JUDGE.md`・`FIX.md`・`JUDGE_FINAL.md`。
- **コードは必ず check.py で実際に動かして確かめる**（Python 3.9 で実行します。頭の中で追うだけで出力を書かない）。

## 仕事H-10：ビジネス実務法務検定3級 20本（H-9 のあと）
- 対象：`design\new_exams\bizlaw\LESSONS.md` の全レッスン
  l-bs1 l-bs2 l-tr1 l-tr2 l-tr3 l-tr4 l-tr5 l-tr6 l-pr1 l-pr2 l-rg1 l-rg2 l-rg3 l-cr1 l-cr2 l-co1 l-co2 l-co3 l-co4 l-cs1
- 読むもの：`bizlaw\SPEC.md`・`LESSONS.md`・`OUTLINE.md`・`JUDGE.md`・`FIX.md`・`JUDGE_FINAL.md`。
- 法律は **2026年12月1日時点** の内容で書く（OUTLINE.md の方針どおり。下請法は「中小受託取引適正化法（取適法）」など、今の名前で）。条文の番号や年は、自信がなければ書かない。

## 1本ずつの進め方（自動の pipeline.sh と同じ順番を、手で行う）
1. **書く**：SPEC.md どおりに1本書き、`<資格>\out\<ID>.json` に保存する（書く係のサブエージェントに任せてよい）。
2. **機械の点検**：`python -I check.py <ID>`（各資格フォルダで実行）。1行目が OK になるまで直す（最大3回。Python は実行結果の値が正しいので、本文・正解・解説を実際の結果に合わせる）。
3. **1回目の採点**：書いた係とは**別のサブエージェント**に `JUDGE.md` と `out\<ID>.json` を渡して採点させ、結果を `judge\<ID>.md` に保存（1行目は「本文だけで解けた: N/40」）。
4. **直す**：`FIX.md` に従って直し、何を直したかを `judge\<ID>_fix.md` に書く。直したらもう一度 check.py を OK にする。
5. **最終確認**：さらに**別のサブエージェント**に `JUDGE_FINAL.md` で確認させ、`judge\<ID>_final.md` に保存（1行目は「本文だけで解けた: N/40」）。
- 4本ずつ並べて進めてよい。

## 決まり
- `out\` と `judge\` 以外のファイルは触らない（SPEC.md・check.py・LESSONS.md なども直さない。おかしいと思ったら報告に書く）。
- `pipeline.sh`・`autorun.sh`・`ai.sh`・`judge.sh` は動かさない（Codex を呼ぶため）。
- 教材・過去問の文章を写さない（SPEC.md の著作権のルール）。
- 課金のあるものは使わない。git もしない。
- 点検結果の保存が止められたときは、前と同じく別の点検係にやり直させる。

## 報告
- 5本ごとに `<資格>\out\_progress.md` に「ID・check.py の結果・最終確認の N/40・残った指摘」を追記。
- H-9 が全部終わった時点で一度報告し、そのあと H-10 に進む。
- アプリへの組み込み（integrate.py）・Web 公開・iOS はこちらで行います。
