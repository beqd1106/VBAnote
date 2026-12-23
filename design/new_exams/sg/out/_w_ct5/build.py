import json, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p1_lesson import SECTIONS
from p2_basic import B
from p3_check import Qc
from p4_drill import Qd
from p5_cards import UNITS, GLOSS
allq = B + Qc + Qd
pos = [0, 1, 2, 3] * 10
random.Random(11).shuffle(pos)
qs, hints = [], {}
for i, (qid, qt, c, w, ex, wx, svc, dif, tags, hint, bn) in enumerate(allq):
    p = pos[i]
    ch = list(w); ch.insert(p, c)
    wexp = {}
    k = 0
    for j in range(4):
        if j == p: continue
        wexp[str(j)] = wx[k]; k += 1
    qs.append({"id": qid, "question": qt, "choices": ch, "correctAnswers": [p], "explanation": ex,
               "wrongChoiceExplanations": wexp, "domain": "control", "service": svc, "difficulty": dif,
               "tags": tags, "beginnerNote": bn if qid.startswith("b-") else None})
    hints[qid] = hint
summary = "ファイアウォール・IDS/IPS・WAF・VPN・検疫・リバースプロキシ、URLフィルタ、無線LAN、メールの認証まで、ネットワークの守りを部門の場面で判断できるようにします。"
d = {"lesson": {"id": "l-ct5", "title": "ネットワークのセキュリティ", "domain": "control", "estimatedMinutes": 25,
                "summary": summary, "sections": [{"heading": h, "body": b} for h, b in SECTIONS]},
     "questions": qs, "cards": {"id": "l-ct5", "units": UNITS}, "hints": hints, "glossary": GLOSS}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l-ct5.json')
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(summary), sum(len(b) for h, b in SECTIONS), len(qs))
