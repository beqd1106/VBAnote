# l-st7 組み立て（部品は _parts_l-st7/）
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-st7'))
from p1_sections import SECTIONS
from p2_basic import BASIC
from p3_confirm import CONFIRM
from p4_drill import DRILL
from p5_cards_hints import UNITS, HINTS, GLOSSARY, LESSON_META

def mk(t, kind):
    if kind == 'b':
        qid, q, ch, ca, ex, w, svc, tags, note = t
    else:
        qid, q, ch, ca, ex, w, svc, tags = t; note = None
    diff = {'b': 1 if int(qid[-2:]) % 3 else 2, 'q': 2 if int(qid[-2:]) % 2 else 3, 'd': 3}[kind]
    return {"id": qid, "question": q, "choices": ch, "correctAnswers": [ca], "explanation": ex,
            "wrongChoiceExplanations": {str(k): v for k, v in sorted(w.items())},
            "domain": "strategy", "service": svc, "difficulty": diff, "tags": tags, "beginnerNote": note}

Q = [mk(t, 'b') for t in BASIC] + [mk(t, 'q') for t in CONFIRM] + [mk(t, 'd') for t in DRILL]
lesson = dict(LESSON_META); lesson["sections"] = SECTIONS
out = {"lesson": lesson, "questions": Q, "cards": {"id": "l-st7", "units": UNITS}, "hints": HINTS, "glossary": GLOSSARY}
with open(os.path.join(D, 'l-st7.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
body = ''.join(s['body'] for s in SECTIONS)
print('本文字数', len(body), '要約', len(lesson['summary']))
for q in Q:
    for k, v in q['wrongChoiceExplanations'].items():
        if not (20 <= len(v) <= 80): print('×理由字数', q['id'], k, len(v))
    if len(q['explanation']) > 220: print('解説長め', q['id'], len(q['explanation']))
    if q['beginnerNote'] and len(q['beginnerNote']) > 40: print('note長い', q['id'])
for g in GLOSSARY:
    if len(g['explanation']) > 60: print('用語長い', g['term'])
for u in UNITS:
    if len(u['goal']) > 40: print('goal長い', u['title'])
    for c in u['cards']:
        if c.get('ex') and len(c['ex']) > 80: print('ex長い', c['head'])
