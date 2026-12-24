本文だけで解けた: 40/40
q-sl3-08 | E | 誤答2の解説「カンマ無しで['日','報','完了']」は実際と違う | 実際はスレッド内でTypeErrorとなり['完了']。解説を「引数の数が合わずエラーになる」へ
d-sl3-07 | D | ヒントが「$$と$priceを続ける」と書き方をほぼ明かす | 「$ を表示する記号と置き換えの記号は別物」程度に抑える
b-sl3-03 | C | 本文・解説の「空白の位置で折り返す」は断定しすぎ（ハイフンでも切れる） | 「空白の位置などで」と書くか、誤答1の解説を「単語の途中では切らない」に絞る

【確認メモ（指摘ではない）】
- 本文・カードの全コード例（reprlib・pprint width=40・textwrap・Template・struct・threading・weakref・array・deque・bisect・heapq・decimal）を Python 3.9 で実行し、記載の出力と一致した。float/Decimal 混在の TypeError、weakref の TypeError（list/dict/str/int）、array の TypeError/OverflowError、Decimal(0.1)+Decimal(0.2)!=Decimal('0.3')、Template の \ 残り、$order_no が order で埋まらない点も確認済み。
- run 付きの問題の出力と正解の選択肢も、実行結果と一致した。
- q-sl3-10 と本文の logging 例：Python 3.9 で何も設定せず実行すると、WARNING と ERROR の2行が標準エラーに「WARNING:root:…」の形で出て、標準出力は空。INFO は出ない。basicConfig(stream=sys.stdout, level=INFO) の例（本文・q-sl3-09）も記載どおり。対話モード（>>>）の例も、logging.info は無表示、warning/error は「レベル名:root:メッセージ」で出ることを確認。
- locale の例：本文に「日本の地域設定の Windows での例で、結果は環境の設定によって変わります」の注記あり。Windows・3.9 で 'Japanese_Japan.932' と '1,234,567' を確認。カードと b-sl3-04 の解説にも「環境で変わる」と書かれている。
- 教材（『Pythonチュートリアル』）の例題の写しと思われるものは見当たらない。
