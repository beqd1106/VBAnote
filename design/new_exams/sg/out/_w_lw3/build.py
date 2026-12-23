# -*- coding: utf-8 -*-
import os, sys, json
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
sys.stdout.reconfigure(encoding='utf-8')
from sec import LESSON
from qb import B
from qq import Q
from qd import D
from cards import CARDS, GLOSSARY
from fix import EXP, SV, HINT, CH

# 正解の位置（40問・各10）
POS = [2,0,3,1,0,2,1,3,2,0,3,1,2,3,0,
       1,3,0,2,3,1,0,2,0,3,1,2,1,3,0,
       2,1,3,0,1,2,0,2,3,1]
# 上の並びを数えて均等でなければ止める
assert [POS.count(i) for i in range(4)] == [10,10,10,10], [POS.count(i) for i in range(4)]

qs, hints = [], {}
i = 0
for kind, rows in (('b', B), ('q', Q), ('d', D)):
    for n, r in enumerate(rows, 1):
        qid = '%s-lw3-%02d' % (kind, n)
        if kind == 'b':
            text, ok, exp, wr, sv, df, tags, hint, note = r
        else:
            text, ok, exp, wr, sv, df, tags, hint = r
            note = None
        p = POS[i]; i += 1
        exp, sv, hint = EXP.get(qid, exp), SV.get(qid, sv), HINT.get(qid, hint)
        items = []
        for c, w in wr:
            new = CH.pop((qid, c), None)
            items.append((new[0], new[1] or w) if new else (c, w))
        items.insert(p, (ok, None))
        qs.append({"id": qid, "question": text, "choices": [c for c, _ in items], "correctAnswers": [p],
                   "explanation": exp, "wrongChoiceExplanations": {str(k): w for k, (_, w) in enumerate(items) if w},
                   "domain": "law", "service": sv, "difficulty": df, "tags": tags, "beginnerNote": note})
        hints[qid] = hint

assert not CH, CH  # 差し替え元が見つからないものがあれば止める
out = {"lesson": LESSON, "questions": qs, "cards": CARDS, "hints": hints, "glossary": GLOSSARY}
path = os.path.join(here, '..', 'l-lw3.json')
with open(path, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# 点検
body = ''.join(s['body'] for s in LESSON['sections'])
print('節', len(LESSON['sections']), '本文', len(body), '要約', len(LESSON['summary']))
longest = [q['id'] for q in qs if len(q['choices'][q['correctAnswers'][0]]) > max(len(c) for k, c in enumerate(q['choices']) if k != q['correctAnswers'][0])]
print('正解が単独で最長', len(longest), longest)
for q in qs:
    e = len(q['explanation'])
    if not 80 <= e <= 220: print('解説の長さ', q['id'], e)
    s = q['service']
    if not 6 <= len(s) <= 14: print('service', q['id'], s)
for t, h in hints.items():
    if not 15 <= len(h) <= 90: print('hint', t, len(h))
for g in GLOSSARY:
    if len(g['explanation']) > 60: print('glossary', g['term'])
for u in CARDS['units']:
    for c in u['cards']:
        if c['t'] == 'point' and (len(c['body']) > 150 or len(c.get('ex', '')) > 80 or len(c['head']) > 16):
            print('card', c['head'], len(c['body']), len(c.get('ex', '')))
    if len(u['title']) > 14 or len(u['goal']) > 40: print('unit', u['title'])
