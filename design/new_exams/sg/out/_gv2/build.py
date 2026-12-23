import json, os, random, collections
D = os.path.dirname(os.path.abspath(__file__))
L = lambda n: json.load(open(os.path.join(D, n), encoding="utf-8"))
text = L("text.json")
items = [("b", L("b.json")), ("q", L("q.json")), ("d", L("d.json"))]
# 正解位置は 0〜3 を10問ずつ（固定の種で並びを決める）
pos = [0, 1, 2, 3] * 10
random.Random(22).shuffle(pos)
qs, hints, i = [], {}, 0
for pre, arr in items:
    for n, x in enumerate(arr, 1):
        qid = "%s-gv2-%02d" % (pre, n)
        a = pos[i]; i += 1
        wr = list(x["w"])
        ch = [w[0] for w in wr]; ch.insert(a, x["c"])
        why = {}
        k = 0
        for j in range(4):
            if j != a:
                why[str(j)] = wr[k][1]; k += 1
        qs.append({"id": qid, "question": x["q"], "choices": ch, "correctAnswers": [a], "explanation": x["ex"],
                   "wrongChoiceExplanations": why, "domain": "gov", "service": x["sv"], "difficulty": x["df"],
                   "tags": x["tags"], "beginnerNote": x["note"]})
        hints[qid] = x["hint"]
out = {"lesson": text["lesson"], "questions": qs, "cards": text["cards"], "hints": hints, "glossary": text["glossary"]}
json.dump(out, open(os.path.join(D, "..", "l-gv2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 目で確かめる用の点検
longest = []
for q in qs:
    n = [len(c) for c in q["choices"]]; a = q["correctAnswers"][0]
    if n[a] == max(n) and n.count(max(n)) == 1: longest.append((q["id"], n[a], sorted(n)[-2]))
    e = len(q["explanation"])
    if not 80 <= e <= 220: print("解説の字数", q["id"], e)
    if q["id"][0] == "b" and q["beginnerNote"] and len(q["beginnerNote"]) > 40: print("note長", q["id"])
print("正解が単独で最長", len(longest), longest)
print("位置", dict(collections.Counter(pos)))
for g in text["glossary"]:
    if len(g["explanation"]) > 60: print("用語説明が長い", g["term"])
