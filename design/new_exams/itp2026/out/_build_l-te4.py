# l-te4 を _parts_l-te4/ の部品から組み立てる
import json, os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '_parts_l-te4')
ns = {}
for f in ['sections.py', 'q_basic.py', 'q_check.py', 'q_drill.py', 'cards.py']:
    exec(open(os.path.join(P, f), encoding='utf-8').read(), ns)
L = dict(ns['LESSON']); L['sections'] = [{"heading": h, "body": b} for h, b in ns['SECTIONS']]
Q, H = [], {}
for t in ns['QB'] + ns['QC'] + ns['QD']:
    i, q, ch, a, ex, w, sv, df, tg, bn, hint = t
    Q.append({"id": i, "question": q, "choices": ch, "correctAnswers": [a], "explanation": ex,
              "wrongChoiceExplanations": w, "domain": L['domain'], "service": sv, "difficulty": df,
              "tags": tg, "beginnerNote": bn})
    H[i] = hint
out = {"lesson": L, "questions": Q, "cards": {"id": L['id'], "units": ns['UNITS']}, "hints": H, "glossary": ns['GLOSSARY']}
json.dump(out, open(os.path.join(D, 'l-te4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(Q), sum(len(b) for _, b in ns['SECTIONS']))
