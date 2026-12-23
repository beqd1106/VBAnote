import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sec import SECTIONS
from qs_b import B
from qs_q import Q
from qs_d import D
from cards import UNITS, GLOSSARY

allq = B + Q + D
assert len(allq) == 40
# 正解位置：4問ごとに0〜3の並べ替えを使い、各10問ずつにする
rnd = random.Random(20261223)
pos = []
for _ in range(10):
    p = [0, 1, 2, 3]; rnd.shuffle(p); pos += p
out_q, hints = [], {}
for i, q in enumerate(allq):
    p = pos[i]
    wrong = list(zip(q["w"], q["x"]))
    choices, wexp = [], {}
    wi = 0
    for k in range(4):
        if k == p:
            choices.append(q["c"])
        else:
            choices.append(wrong[wi][0]); wexp[str(k)] = wrong[wi][1]; wi += 1
    out_q.append({"id": q["id"], "question": q["q"], "choices": choices, "correctAnswers": [p],
                  "explanation": q["e"], "wrongChoiceExplanations": wexp, "domain": "mgmt",
                  "service": q["s"], "difficulty": q["d"], "tags": q["t"],
                  "beginnerNote": q.get("bn") if q["id"].startswith("b-") else None})
    hints[q["id"]] = q["h"]
lesson = {"id": "l-mg1", "title": "情報セキュリティの考え方", "domain": "mgmt", "estimatedMinutes": 18,
          "summary": "機密性・完全性・可用性と4つの性質、事象とインシデント、need-to-know、多層防御、ゼロトラスト、バイデザイン、責任共有、外部委託と生成AIの使い方を、部門の場面で学びます。",
          "sections": SECTIONS}
d = {"lesson": lesson, "questions": out_q, "cards": {"id": "l-mg1", "units": UNITS}, "hints": hints, "glossary": GLOSSARY}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l-mg1.json")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved", len(json.dumps(d, ensure_ascii=False)))
