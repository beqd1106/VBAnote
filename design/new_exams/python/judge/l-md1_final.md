本文だけで解けた: 40/40

重大な指摘なし

確認メモ（指摘ではありません）
- 正解と食い違った問題：なし（本文だけで40問すべて正解と一致）。
- Python 3.9 で実際に動かして確認：
  - 2ファイル問題 q-05（設定を読み込み→6）・q-06（7のあと NameError）・q-11（10 2）・d-02（220のあと NameError）・d-07（準備完了→月次処理）・q-13（main 開始のあと ImportError: attempted relative import with no known parent package）はすべて正解どおり。
  - パッケージ（from shop import calc、import shop.calc.tax が ModuleNotFoundError、__all__=['daily'] で import * すると daily だけ）も本文・正解どおり。
  - 本文・カードの例（billing の対話例、ledger の from 取り込み 0 と 5、dir() の出力、math の pi、floor/sqrt/ceil、sys.path）、q-01・q-02・q-09、d-01・d-09、自作 random.py が先に読み込まれる動きも記述どおり。
- 本文・カード・解説・×の理由の間の矛盾、教材の写しの疑い、選択肢の見た目だけで当たる問題は見つからず。
