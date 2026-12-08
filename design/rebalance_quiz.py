"""カード教材で「説明カードが長く続いて問題が出てこない」所に、問題をはさむ。

ユーザー要望（2026-12-08）：レッスンを読んでいて問題が来ない区切りがある
（例：AWS「可用性・弾力性・スケーラビリティ」の最初の区切りは説明9枚のあとに1問）。

やり方
- 区切りの中で、説明カード(point)が MAX_RUN 枚より多く続く所を探す
- その連続を約 CHUNK 枚ずつに分け、各かたまりの直後に、そのかたまりの文と一番近い問題を1つはさむ
  （根拠のカードより後に置くので、読んだ内容で解ける）
- はさむ問題は、まだカードで使っていない ランダム問題(drill) だけから選ぶ
  （確認問題を使うとパターンA/B/Cが「解答済み」になってしまうので使わない）
- 近さは文字2-gramの重なり。MIN_SCORE 未満なら無理にはさまない
- 先に、もとからある問題を「答えの説明を読み終えた直後」まで前へ動かす（move_earlier）
- 「読んだらすぐ解ける」ことを守る：正解の選択肢の文字の ANS_COVER 以上が、
  それまでに読んだカードに出てくる問題だけを使う（計算問題などは自然に外れる）

  python -I design/rebalance_quiz.py fe/l-te1   # 指定したレッスンだけ（作り直したときはこれ）
  python -I design/rebalance_quiz.py            # 全資格を直して cards_v1 に書き戻す
  注意：同じカードに2回かけない（2回目でさらに問題が増える）。2026-12-08 に全資格へ1回かけ済み
  python -I design/rebalance_quiz.py --dry      # 数だけ見る
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "Resources"
CARDS = ROOT / "design" / "cards_v1"
MAX_RUN, CHUNK, MIN_SCORE, ANS_COVER, MOVE_MIN = 3, 3, 0.06, 0.5, 2


MOVED = [0]


def grams(s):
    s = "".join(ch for ch in s if not ch.isspace())
    return {s[i:i + 2] for i in range(len(s) - 1)}


def q_text(q):
    ok = " ".join(q["choices"][i] for i in q["correctAnswers"])
    return q["question"] + " " + ok + " " + q.get("explanation", "")


def score(qg, pg):
    if not qg or not pg:
        return 0.0
    return len(qg & pg) / len(qg)


def dump(c, compact=False):
    """元のファイルと同じ形（カード1枚を1行）で書く"""
    sep = (",", ":") if compact else (", ", ": ")
    j = lambda v: json.dumps(v, ensure_ascii=False, separators=sep)
    NL = "\n"
    units = []
    for u in c["units"]:
        head = "".join(f"      {j(k)}: {j(v)},{NL}" for k, v in u.items() if k != "cards")
        cards = ("," + NL).join("        " + j(k) for k in u["cards"])
        units.append("    {" + NL + head + '      "cards": [' + NL + cards + NL + "      ]" + NL + "    }")
    top = "".join(f"  {j(k)}: {j(v)},{NL}" for k, v in c.items() if k != "units")
    return "{" + NL + top + '  "units": [' + NL + ("," + NL).join(units) + NL + "  ]" + NL + "}" + NL


def pgrams(k):
    return grams(k.get("head", "") + k.get("body", "") + k.get("ex", ""))


def move_earlier(cards, read, Q):
    """区切りの中の問題を、答えの説明を読み終えた直後まで前へ動かす（後ろへは動かさない）。
    答えの文字の重なりが、元の位置と同じくらい（-0.05）かつ ANS_COVER 以上になった最初の所。"""
    points = [k for k in cards if k["t"] == "point"]
    prefix, acc = [], set(read)
    for k in points:
        acc = acc | pgrams(k)
        prefix.append(acc)
    place, moved, before = {}, 0, 0  # place[j] = 説明j枚目の直後に置く問題
    for k in cards:
        if k["t"] == "point":
            before += 1
            continue
        q = Q.get(k.get("q"))
        target = before - 1
        if q and before > 0:
            a = grams(" ".join(q["choices"][x] for x in q["correctAnswers"]))
            if a:
                cov = lambda j: len(a & prefix[j]) / len(a)
                need = max(ANS_COVER, cov(before - 1) - 0.05)
                if cov(before - 1) >= ANS_COVER:
                    first = next(j for j in range(before) if cov(j) >= need)
                    if before - 1 - first >= MOVE_MIN:
                        target, moved = first, moved + 1
        place.setdefault(target, []).append(k)
    out = list(place.get(-1, []))
    for j, k in enumerate(points):
        out.append(k)
        out.extend(place.get(j, []))
    return out, moved


def rebalance(exam, dry, only=None):
    ls = json.loads((RES / f"{exam}_lessons.json").read_text(encoding="utf-8"))
    qs = json.loads((RES / f"{exam}_questions.json").read_text(encoding="utf-8"))
    qs = qs if isinstance(qs, list) else qs["questions"]
    Q = {q["id"]: q for q in qs}
    added = 0
    for l in ls:
        p = CARDS / exam / f"{l['id']}.json"
        if only is not None and l["id"] not in only:
            continue
        if not p.exists():
            continue
        raw = p.read_text(encoding="utf-8")
        compact = '{"t":"' in raw
        c = json.loads(raw)
        used = {k["q"] for u in c["units"] for k in u["cards"] if k["t"] == "quiz"}
        pool = [i for key in ("drillQuizIds",)
                for i in (l.get(key) or []) if i in Q and i not in used]
        pool = list(dict.fromkeys(pool))
        qg = {i: grams(q_text(Q[i])) for i in pool}
        changed = False
        ans = {i: grams(" ".join(Q[i]["choices"][x] for x in Q[i]["correctAnswers"])) for i in pool}
        read = set()  # このレッスンでここまでに読んだカードの文字
        for u in c["units"]:
            u["cards"], mv = move_earlier(u["cards"], read, Q)
            if mv:
                changed = True
                MOVED[0] += mv
            out, run = [], []

            def flush(run):
                nonlocal added, changed
                if len(run) <= MAX_RUN:
                    out.extend(run)
                    return
                n = -(-len(run) // CHUNK)  # かたまりの数
                size = -(-len(run) // n)
                for ci in range(n):
                    part = run[ci * size:(ci + 1) * size]
                    out.extend(part)
                    if ci == n - 1:
                        break  # 最後のかたまりの後は元の問題（または区切りの終わり）
                    pg = grams(" ".join(k.get("head", "") + k.get("body", "") for k in part))
                    seen = read | grams(" ".join(k.get("head", "") + k.get("body", "") + k.get("ex", "") for k in out if k["t"] == "point"))
                    ok = [i for i in pool if i not in used and ans[i] and len(ans[i] & seen) / len(ans[i]) >= ANS_COVER]
                    best = max(((score(qg[i], pg), i) for i in ok), default=(0, None))
                    if best[1] and best[0] >= MIN_SCORE:
                        out.append({"t": "quiz", "q": best[1]})
                        used.add(best[1])
                        added += 1
                        changed = True

            for k in u["cards"]:
                if k["t"] == "point":
                    run.append(k)
                else:
                    flush(run)
                    run = []
                    out.append(k)
            flush(run)
            u["cards"] = out
            read |= grams(" ".join(k.get("head", "") + k.get("body", "") + k.get("ex", "") for k in out if k["t"] == "point"))
        if changed and not dry:
            p.write_text(dump(c, compact), encoding="utf-8")
    return added


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    targets = [a for a in sys.argv[1:] if "/" in a]
    total = 0
    for d in sorted(CARDS.iterdir()):
        if targets:
            only = {t.split("/")[1] for t in targets if t.split("/")[0] == d.name}
            if not only:
                continue
        else:
            only = None
        if d.is_dir():
            n = rebalance(d.name, dry, only)
            total += n
            print(d.name, "はさんだ問題", n)
    print("合計 はさんだ", total, "前へ動かした", MOVED[0], "(dry)" if dry else "")
