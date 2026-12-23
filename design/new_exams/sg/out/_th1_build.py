import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _th1_sections import S
from _th1_q1 import B
from _th1_q2 import Q
from _th1_q3 import D
from _th1_cards import UNITS, GLOSSARY

POS = {
 'b': [0,1,2,3,1,2,3,0,2,3,0,1,3,0,2],
 'q': [1,3,0,2,0,3,1,2,1,0,3,2,0,1,3],
 'd': [2,0,1,3,2,0,3,1,2,3],
}
questions, hints = [], {}
for grp, items in (('b', B), ('q', Q), ('d', D)):
    assert len(items) == len(POS[grp]), (grp, len(items))
    for it, pos in zip(items, POS[grp]):
        qid, qt, correct, wrongs, expl, wex, svc, diff, tags, hint, bn = it
        ch = list(wrongs); ch.insert(pos, correct)
        w = {}
        wi = 0
        for i in range(4):
            if i == pos: continue
            w[str(i)] = wex[wi]; wi += 1
        questions.append({"id": qid, "question": qt, "choices": ch, "correctAnswers": [pos],
            "explanation": expl, "wrongChoiceExplanations": w, "domain": "threat",
            "service": svc, "difficulty": diff, "tags": tags, "beginnerNote": bn})
        hints[qid] = hint
lesson = {"id": "l-th1", "title": "脅威・脆弱性と不正が起きる仕組み", "domain": "threat", "estimatedMinutes": 20,
  "summary": "脅威の種類、マルウェアの特徴、脆弱性（技術・人・組織）、攻撃者の動機、不正が起きる仕組みを、部門の場面で見分ける力をつけます。",
  "sections": [{"heading": h, "body": b} for h, b in S]}
out = {"lesson": lesson, "questions": questions, "cards": {"id": "l-th1", "units": UNITS}, "hints": hints, "glossary": GLOSSARY}
with open(os.path.join(HERE, "l-th1.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("body", sum(len(b) for _, b in S), "summary", len(lesson["summary"]))
