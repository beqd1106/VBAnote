# l-st5 組み立て（部品は _parts_l-st5/）
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-st5'))
from p1_sections import SECTIONS
from p2_basic import BASIC
from p3_confirm import CONFIRM
from p4_drill import DRILL
from p5_cards_hints import UNITS, HINTS, GLOSSARY, LESSON_META

def mk(t, kind):
    n = int(t['id'][-2:])
    diff = {'b': 1 if n % 3 else 2, 'q': 2 if n % 2 else 3, 'd': 3}[kind]
    return {"id": t['id'], "question": t['question'], "choices": t['choices'], "correctAnswers": [t['ans']],
            "explanation": t['explanation'], "wrongChoiceExplanations": t['wrong'],
            "domain": "strategy", "service": t['service'], "difficulty": diff, "tags": t['tags'],
            "beginnerNote": t.get('note') if kind == 'b' else None}

out = {"lesson": dict(LESSON_META, sections=SECTIONS),
       "questions": [mk(t, 'b') for t in BASIC] + [mk(t, 'q') for t in CONFIRM] + [mk(t, 'd') for t in DRILL],
       "cards": {"id": "l-st5", "units": UNITS}, "hints": HINTS, "glossary": GLOSSARY}
json.dump(out, open(os.path.join(D, 'l-st5.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(out['questions']), sum(len(s['body']) for s in SECTIONS))
