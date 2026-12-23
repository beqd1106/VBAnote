# -*- coding: utf-8 -*-
import json, os, random
here = os.path.dirname(os.path.abspath(__file__))
ns = {}
for f in ('sec.py', 'qb.py', 'qq.py', 'qd.py', 'cards.py', 'ext.py'):
    exec(open(os.path.join(here, f), encoding='utf-8').read(), ns)

rng = random.Random(606)
pos = [0]*10 + [1]*10 + [2]*10 + [3]*10
while True:
    rng.shuffle(pos)
    if all(len(set(pos[i:i+4])) > 1 for i in range(37)):
        break

questions, hints, n = [], {}, 0
def add(qid, text, right, wrongs, ex, service, tags, diff, note, hint):
    global n
    p = pos[n]; n += 1
    items = list(wrongs); items.insert(p, (right, None))
    questions.append({"id": qid, "question": text, "choices": [c for c, _ in items], "correctAnswers": [p],
        "explanation": ex + ns["EXT"][qid], "wrongChoiceExplanations": {str(i): r for i, (_, r) in enumerate(items) if r},
        "domain": "gov", "service": service, "difficulty": diff, "tags": tags, "beginnerNote": note})
    hints[qid] = hint

for i, x in enumerate(ns['B'], 1):
    add(f'b-gv6-{i:02d}', *x)
for i, (t, r, w, ex, s, tg, df, h) in enumerate(ns['Q'], 1):
    add(f'q-gv6-{i:02d}', t, r, w, ex, s, tg, df, None, h)
for i, (t, r, w, ex, s, tg, h) in enumerate(ns['D'], 1):
    add(f'd-gv6-{i:02d}', t, r, w, ex, s, tg, 3, None, h)

lesson = {"id": "l-gv6", "title": "データと AI の活用", "domain": "gov", "estimatedMinutes": 18,
    "summary": "データの種類と分析の手法、判断をゆがめる偏り、識別AI・生成AI・AIエージェントの使いどころと、人が関わる仕組みを部門の場面で学びます。",
    "sections": ns['S']}
glossary = [
    {"term": "オープンデータ", "explanation": "二次利用の条件を示し、誰でも使いやすい形で公開されたデータ。"},
    {"term": "統計的バイアス", "explanation": "集め方や測り方が原因で、結果が実態から一定の方向にずれること。"},
    {"term": "教師あり学習", "explanation": "正解が付いたデータから学び、新しいデータを分類・予測する方法。"},
    {"term": "RAG", "explanation": "関連する文書を検索してAIに渡し、それを基に回答させる仕組み。"},
    {"term": "AIエージェント", "explanation": "目的に向けて手順を組み立て、道具を使って作業を進めるAI。"},
    {"term": "ガードレール", "explanation": "AIの望ましくない動作や出力を防ぐための制限や確認の仕組み。"},
]
data = {"lesson": lesson, "questions": questions, "cards": {"id": "l-gv6", "units": ns['U']}, "hints": hints, "glossary": glossary}
out = os.path.join(here, '..', 'l-gv6.json')
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print('sections', len(ns['S']), sum(len(s['body']) for s in ns['S']))
for q in questions:
    L = [len(c) for c in q['choices']]; a = q['correctAnswers'][0]
    others = [l for i, l in enumerate(L) if i != a]
    if L[a] >= max(others) + 5 or not 80 <= len(q['explanation']) <= 220:
        print(q['id'], 'len', L, 'ans', a, 'ex', len(q['explanation']))
    if q['beginnerNote'] and len(q['beginnerNote']) > 40: print(q['id'], 'note')
for k, h in hints.items():
    if not 15 <= len(h) <= 90: print(k, 'hint', len(h))
for g in glossary:
    if len(g['explanation']) > 60: print('gloss', g['term'])
