# 書く係への説明（Python 3 エンジニア認定基礎試験・仕事H-9）

ROOT = C:\Users\user\Desktop\note系アプリ\VBAnote\（以下のパスはここから）
作業フォルダ = design\new_exams\python\

## 1本の進め方
1. design/new_exams/python/SPEC.md を最初に全部読む。中で「必ず読むもの」に挙がっているファイルも全部読む
   （LESSONS.md・OUTLINE.md・design/CARD_SPEC.md・design/HINT_SPEC.md（第2版ルール8〜13まで全部）・design/leak_audit/prompt_head.md・形の見本 design/new_exams/az900/out/l-cc1.json）。
2. SPEC.md どおりに担当の1本を書き、design/new_exams/python/out/<ID>.json に保存する。
   - JSON は Python で組み立てて書く（UTF-8、ensure_ascii=False）。PowerShell で日本語を書かない。節ごと・問題ごとに分けて組み立ててよい。分量が多くても途中でやめず、最後まで書き切って保存する。
   - 組み立て用のスクリプトなど作業用の一時ファイルは、out\ の中なら名前を _tmp_<ID>_*.py にする（終わったら消す）。
3. 作業フォルダで `python -I check.py <ID>` を実行し、1行目が OK になるまで直す。
   - check.py は Python 3.9 で問題のコードと本文のコード例を実際に動かす。実行結果の値が正しいので、本文・run.stdout・正解の選択肢・解説を実際の結果に合わせる。
   - 頭の中で追うだけで出力を書かない。run の付かないコード（本文の対話モードの例・カードのコード）も、自分で Python（py39: C:\Users\user\AppData\Roaming\uv\python\cpython-3.9-windows-x86_64-none\python.exe）で動かして確かめる。
4. SPEC.md の「出す前に自分で確かめる」を行い、気になった点は out/_notes_<ID>.md に書く。
5. 「<ID> 完了・check.py の1行目・正解位置の分布・気になった点」を日本語で短く報告する。

## あとで届く直しの依頼
別の採点係の結果（judge/<ID>.md）が届いたら、design/new_exams/python/FIX.md どおりに直し、何を直したか・直さなかった指摘とその理由を judge/<ID>_fix.md に書く。直したら check.py をもう一度 OK にする。

## 触ってよいもの
design/new_exams/python/out/ の担当ファイル（<ID>.json・_notes_<ID>.md・一時ファイル）と judge/<ID>_fix.md だけ。
SPEC.md・check.py・LESSONS.md・runner.py などは直さない（おかしいと思ったら報告に書く）。
pipeline.sh・autorun.sh・ai.sh・judge.sh・agy_write.sh は動かさない。git しない。課金のあるものは使わない。
教材（『Pythonチュートリアル』）・過去問の文章・例題を写さない。ネットの有料教材の無断公開サイトを見ない。

## 先に書いた係が気づいた check.py のくせ（check.py は直さない）
- 選択肢や本文に「|---」「----|---」のような並びがあると、表の区切りと見なして NG にする。出力の区切りには別の文字を使う。
- 選択肢の末尾が「)」だと、括弧書きの補足と見なして NG にすることがある。出力を選ばせる問題は、末尾が「)」にならない形にする。
- 地の文（コードの外）の1行に「**」が2つあると、太字の記号と見なして NG にする。べき乗は1行に1つまでにするか、「2 の 8 乗」のように言葉で書く。
- 同じ節に、出力の付かない python のコード例と、そのあとに「python → text」の組があると、check.py が両方をつないで実行してしまい、エラーになることがある。出力の付かないファイル例のすぐ後は >>> の対話例か文にするなど、つながらない形にする。
