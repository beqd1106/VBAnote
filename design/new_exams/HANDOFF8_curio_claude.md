# 指示書8（キュリオ側の Claude 向け）：講義動画の台本の続き（ITIL → PMA → 基本情報）

指示書7（ITパスポート49本・生成AIパスポート23本）、おつかれさまでした。72本とも受け取り、こちらで音声・動画づくりの順番待ちに入れました。
- Veo の読みは「ビオ」にそろえました（l-gen1 を直しました）。
- l-cs5 は、こちらの Codex で直してから動画にします。

今回も同じやり方で、**台本の JSON と点検結果だけ**を作ってください。書き方・点検のしかた・決まりは、指示書7（`HANDOFF7_curio_claude.md`）とまったく同じです。最初に指示書7と、講義フォルダの `SCRIPT_SPEC.md`・`JUDGE_SPEC.md` を読み直してください。

## 作業フォルダ
`C:\Users\user\Desktop\note系アプリ\資格note講義動画\2_作るためのもの\`（講義フォルダ）
保存先のフォルダ（`scripts/itil` など）と `judge/` の中のフォルダは、作ってあります。

## 仕事H-3：ITIL ファンデーション 19本（先にやる）
- 対象：`C:\Users\user\Desktop\note系アプリ\VBAnote\Resources\itil_lessons.json` の全レッスン（l-tm1 〜 l-cs1、並び順が第N回）
- 保存先：`scripts/itil/<レッスンID>.json`
- 先頭の項目：`{"exam":"itil","examName":"ITIL ファンデーション","lessonId":"…","no":N,"title":"<lessons.json の title そのまま>","segs":[...]}`
- 注意：
  - ITIL は Version 5 の内容です。レッスン本文の表記（用語・訳語）に合わせ、本文にない ITIL 4 との違いを足さないでください。
  - 公式書籍や PDF は使いません。レッスン本文だけを根拠にします。
  - 「ITIL®」の登録商標の表示は、台本では不要です。

## 仕事H-4：プロジェクトマネジメント・アソシエイト 20本
- 対象：`Resources\pma_lessons.json`（l-ov1 〜 l-cs1）
- 保存先：`scripts/pma/`。exam は `"pma"`、examName は `"プロジェクトマネジメント・アソシエイト"` です。

## 仕事H-5：基本情報技術者試験 53本
- 対象：`Resources\fe_lessons.json`（l-th1 〜 l-al6）
- 保存先：`scripts/fe/`。exam は `"fe"`、examName は `"基本情報技術者試験"` です。
- 注意（計算と擬似言語が多い資格です）：
  - 2進数・論理演算・稼働率・サブネットなど、答えを言う所は**必ず Python で確かめて**ください。確かめた式と結果は `scripts/fe/_verify/<ID>.py` に残します。
  - 擬似言語やプログラムは、読み上げでは追えません。コードを1行ずつ読み上げず、「何をしているか」と「どこで値が変わるか」を言葉で説明してください。スライドには code の種類がないので、コードは載せません。処理の流れは point や example で短く示してください。
  - 記号（≦・≠・mod など）は、say では「以下」「等しくない」「割った余り」と言葉にします。

## 報告
- 10本ごとに、各フォルダの `_progress.md` に「終わったID・字数・ok かどうか」を追記してください。
- H-3・H-4・H-5 がそれぞれ終わった時点で、一度ずつ報告してください。
- 3回の点検でも ok にならなかったものは、そのまま残して報告に書いてください。
- 決まり（指示書7と同じ）：
  - ほかのファイルは触らない。`mk_scripts.py` は動かさない。
  - 課金が発生するものは使わない。git もしない。
  - 点検結果のファイルの保存が止められたときは、別の点検係にやり直させる（前回と同じやり方）。

## 追加（12/23 昼）：仕事H-6・H-7（H-3〜H-5 の前でも後でもよいが、**H-6 を最優先**）
こちらの Codex の週の利用枠が切れたため、自動で作っていた分をお願いします。

### 仕事H-6：AWS ソリューションアーキテクト アソシエイト（SAA）の残り 21本
- 対象：`Resources\saa_lessons.json` のうち、次の21本（並び順が第N回。no はファイルの並び順で数える）
  l-sc6 l-sc7 l-rs2 l-rs3 l-rs4 l-rs5 l-rs6 l-rs7 l-pf1 l-pf2 l-pf3 l-pf4 l-pf5 l-pf6 l-pf7 l-co1 l-co2 l-co3 l-co4 l-cs1 l-rs8
- 保存先：`scripts/saa/`。exam は `"saa"`、examName は `"AWS ソリューションアーキテクト アソシエイト"`。
- l-sc6・l-sc7・l-rs2 は書きかけ・点検が ok でない台本が既にあります。**上書きして書き直してください**（judge/saa/ の古い結果も上書き）。
- できている6本（l-sc1〜l-sc5・l-rs1）は触らない。手本として読むのはよい。
- AWS のサービス名は、レッスン本文の表記（現行の名前）に合わせる。

### 仕事H-7：AZ-900 Azure Fundamentals 20本
- 対象：`Resources\az900_lessons.json`（l-cc1 〜 l-cs1）
- 保存先：`scripts/az900/`（フォルダは作ってください）、`judge/az900/`。exam は `"az900"`、examName は `"AZ-900 Azure Fundamentals"`。

進め方・点検・報告のしかたは、ほかの仕事と同じです。

## 追加（12/23 夜）：仕事H-8（H-6・H-7 のあと）
### 仕事H-8：ITパスポート l-cs5 の書き直し
- `scripts/itp/l-cs5.json` は、前に点検が ok になりませんでした（`judge/itp/l-cs5.json` に指摘があります）。指摘を読んで書き直し、点検が ok になるまで直してください。
- exam は `"itp"`、examName は `"ITパスポート"`。ほかの itp の台本は触らない。
