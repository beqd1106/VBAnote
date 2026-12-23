import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p1_sections import LESSON
from p2_basic import B
from p3_confirm import Qs
from p4_drill import Ds
from p5_cards import UNITS, GLOSSARY

questions, hints = [], {}
for q, h in B + Qs + Ds:
    questions.append(q)
    hints[q["id"]] = h
out = {"lesson": LESSON, "questions": questions,
       "cards": {"id": "l-th2", "units": UNITS}, "hints": hints, "glossary": GLOSSARY}
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "l-th2.json")
with open(dst, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(len(questions), sum(len(s["body"]) for s in LESSON["sections"]))
