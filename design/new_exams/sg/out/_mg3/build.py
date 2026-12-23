import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sections import SECTIONS
from qs_basic import B
from qs_case import C
from cards import UNITS, GLOSSARY

allq = B + C
assert len(allq) == 40
rnd = random.Random(20261223)
pos = []
for _ in range(10):
    p = [0, 1, 2, 3]
    rnd.shuffle(p)
    pos += p
out_q, hints = [], {}
for i, t in enumerate(allq):
    qid, qq, cor, wrongs, expl, svc, diff, tags, bn, hint = t
    p = pos[i]
    choices, wexp = [], {}
    wi = 0
    for k in range(4):
        if k == p:
            choices.append(cor)
        else:
            choices.append(wrongs[wi][0])
            wexp[str(k)] = wrongs[wi][1]
            wi += 1
    out_q.append({"id": qid, "question": qq, "choices": choices, "correctAnswers": [p], "explanation": expl,
                  "wrongChoiceExplanations": wexp, "domain": "mgmt", "service": svc, "difficulty": diff,
                  "tags": tags, "beginnerNote": bn if qid.startswith("b-") else None})
    hints[qid] = hint
lesson = {"id": "l-mg3", "title": "リスク対応と対応計画", "domain": "mgmt", "estimatedMinutes": 18,
          "summary": "回避・低減・移転・保有の4つの選択肢、残留リスク、優先順位、対応計画の書き方、リスクコミュニケーションを、部門の場面で学びます。",
          "sections": [{"heading": h, "body": b} for h, b in SECTIONS]}
d = {"lesson": lesson, "questions": out_q, "cards": {"id": "l-mg3", "units": UNITS}, "hints": hints, "glossary": GLOSSARY}
with open(os.path.join(HERE, "..", "l-mg3.json"), "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print("saved")
