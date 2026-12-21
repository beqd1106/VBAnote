import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-sb7'))
from p1_sections import LESSON, SECTIONS
from p2_qb import QB
from p3_qq import QQ
from p4_qd import QD
from p5_cards import UNITS
from p6_hints import HINTS, GLOSSARY

def mk(t):
    i, q, ch, a, ex, w, sv, df, tg, bn = t
    return {"id": i, "question": q, "choices": ch, "correctAnswers": [a], "explanation": ex,
            "wrongChoiceExplanations": {str(k): v for k, v in sorted(w.items())},
            "domain": LESSON["domain"], "service": sv, "difficulty": df, "tags": tg, "beginnerNote": bn}

lesson = dict(LESSON); lesson["sections"] = SECTIONS
out = {"lesson": lesson, "questions": [mk(t) for t in QB + QQ + QD],
       "cards": {"id": LESSON["id"], "units": UNITS}, "hints": HINTS, "glossary": GLOSSARY}
with open(os.path.join(D, 'l-sb7.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('written', len(out['questions']))
