"""説明カードが LIMIT 枚以上続く所を、直前の問題を同じ区切りの中で後ろへずらして割る。
後ろへ動かすだけなので「根拠カードを読んでから解く」は崩れない。
  python -I design/spread_quiz.py itp/l-cs2 ...   （引数なしで全レッスン）
2026-12-09 作り直したカードで、Codexが問題を区切りの頭に寄せ、後半＋次の区切りの頭がつながって7〜9枚続いたため。
"""
import glob, json, os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rebalance_quiz import dump  # noqa: E402

LIMIT = 7
ROOT = Path(__file__).resolve().parent / "cards_v1"


def runs_max(units):
    run = m = 0
    for u in units:
        for c in u["cards"]:
            run = run + 1 if c["t"] == "point" else 0
            m = max(m, run)
    return m


def flat(units):
    return [(ui, ci) for ui, u in enumerate(units) for ci in range(len(u["cards"]))]


def fix(units):
    moved = 0
    while True:
        cur = runs_max(units)
        if cur < LIMIT:
            return moved
        best = None
        for ui, u in enumerate(units):
            for ci, c in enumerate(u["cards"]):
                if c["t"] == "point":
                    continue
                for nj in range(ci + 1, len(u["cards"])):
                    cards = u["cards"][:]
                    q = cards.pop(ci)
                    cards.insert(nj, q)
                    trial = [dict(x, cards=cards) if i == ui else x for i, x in enumerate(units)]
                    m = runs_max(trial)
                    # 同じ改善なら動かす距離が短い方
                    key = (m, nj - ci)
                    if m < cur and (best is None or key < best[0]):
                        best = (key, ui, cards)
        if best is None:
            return moved
        units[best[1]]["cards"] = best[2]
        moved += 1


def main():
    targets = [a for a in sys.argv[1:] if "/" in a]
    files = [ROOT / f"{t}.json" for t in targets] or sorted(Path(p) for p in glob.glob(str(ROOT / "*" / "*.json")))
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        before = runs_max(d["units"])
        n = fix(d["units"])
        if n:
            f.write_text(dump(d, '"t":"' in f.read_text(encoding="utf-8")), encoding="utf-8")
        if n or before >= LIMIT:
            print(f.parent.name + "/" + f.stem, before, "->", runs_max(d["units"]), "moved", n)


if __name__ == "__main__":
    main()
