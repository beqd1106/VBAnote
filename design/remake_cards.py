"""1本のレッスンのカードを作り直す（card_run.py の流れをそのまま使う）。
  python -I design/remake_cards.py fe l-te1
作り直す前に cards_v1/<exam>/<id>.json と card_judge/<exam>/<id>.result.json を消しておく（古い版は cards_old/ に）。
2026-12-08 FE「データベース」：前回は1文ずつのカードが275枚・区切り9つになり、説明が数十枚続いて問題が来なかった。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import card_run as R  # noqa: E402

EXTRA = """
追加の注意（このレッスンは長いので特に）：
- point カードは1枚に1つの話を2〜3文でまとめる。1文だけのカードを並べない。同じ head を何枚も続けない。
- 区切りは「point 4〜7枚＋基礎問題1〜2問」に収める。長文の1節を区切り1つにしない（1節を2〜3区切りに分けてよい）。目安は区切り12〜18個・point 全体70〜110枚。
- 基礎問題は、その答えの根拠カードの直後（遅くとも2枚後）に置く。区切りの最後にまとめて置かない。
"""
R.CONVERT = R.CONVERT + EXTRA

if __name__ == "__main__":
    R.one(sys.argv[1], sys.argv[2])
    print(R.json.loads(R.STATUS.read_text(encoding="utf-8")).get(f"{sys.argv[1]}/{sys.argv[2]}"))
