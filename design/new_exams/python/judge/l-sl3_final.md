本文だけで解けた: 40/40

重大な指摘なし

## 確認の内容（Python 3.9.x で実行。スクリプトは scratchpad の l_sl3_final.py ほか）
- 本文・カードのコード例（reprlib / pprint / textwrap / Template / struct / threading / logging / weakref / array / deque / bisect / heapq / decimal）の出力は、本文の ```text と一致。
- logging：設定なしは WARNING 以上が標準エラー出力（stderr）に「WARNING:root:…」で出て、info・debug は出ない。basicConfig(stream=sys.stdout, level=INFO) では DEBUG だけが出ない。本文の対話例どおり。
- locale：setlocale(LC_ALL,'') は 'Japanese_Japan.932'、format_string('%d',1234567,grouping=True) は '1,234,567'（本文どおり）。
- textwrap：wrap(width=24) は本文の3行リスト。'a well-known fact' を width=8 で折ると ['a well-', 'known', 'fact']（ハイフン後ろで切れる）。ハイフン無しの単語は幅を超える長さのときだけ途中で切れる（本文の説明どおり）。q-sl3-02 は 3 と 'shipped and will'。選択肢2の fill の長さ54・2文字目 'o' も正しい。
- q-sl3-08 の4つの選択肢の出どころ：
  - args=('日報',) → ['日報', '完了']（正解）
  - args=('日報')（カンマ無し・文字列）→ スレッド内で TypeError（引数2つ）となり log=['完了']（選択肢「['完了']」の出どころ）
  - args=(('日報',),) → [('日報',), '完了']（選択肢「[('日報',), '完了']」の出どころ。解説の「タプルが丸ごと1つの引数」と合う）
  - ['完了', '日報'] は join() 無しで起こりうる順番（解説の説明と矛盾しない）。
  - Thread に stop/terminate は無い（本文・選択肢の説明どおり）。
- struct：'<HI' は6バイト・(7, 2500)、calcsize('<HHI') は8、unpack('<H') は (500,)。
- weakref：WeakValueDictionary は del 後 True→False。list・dict・str・int は weakref.ref で TypeError、自作クラスは作れる。
- array：'i' に 2.5・文字列は TypeError、2**40 は OverflowError。
- deque・bisect（2 1、[800,500,300,0]、insort は None）・heapq（heapify 後 [2,4,9,7]）・Decimal（0.6000000000000001 / 0.60 / 59.70、Decimal(0.1) の長い値、float 混在は TypeError、120.0、prec 28）はすべて本文・問題・解説どおり。
- Template：'$$$usd'→'$12'、'$order_no' に 'order' は入らず KeyError、バックスラッシュはそのまま残る（'単価\500'）、safe_substitute は ${count} を波かっこごと残す。
- 40問を本文だけで解いた結果、すべて正解と一致。

## 補足（重大ではないので指摘に含めない）
- 『Pythonチュートリアル』の例（set('supercalifragilisticexpialidocious')、'${village}folk'、AsyncZip 等）とは別の題材で、F（写し）に当たる箇所は無い。
- X（見た目だけで当たる選択肢）に当たる問題も見つからなかった。
