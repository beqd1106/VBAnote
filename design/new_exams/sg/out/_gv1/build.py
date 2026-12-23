import json, os, random, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
RAW = []
def add(i, q, ok, wrong, exp, service, diff, tags, hint, note=None):
    RAW.append((i, q, ok, wrong, exp, service, diff, tags, hint, note))
G = {"add": add}
for f in ['sections.py', 'qb.py', 'qq.py', 'qd.py', 'cards.py', 'polish.py']:
    exec(compile(open(os.path.join(D, f), encoding='utf-8').read(), f, 'exec'), G)

# 正解位置を各10問ずつに（同じ位置が3問続かないように）
rng = random.Random(20261224)
pos = [0, 1, 2, 3] * 10
while True:
    rng.shuffle(pos)
    if not any(pos[i] == pos[i+1] == pos[i+2] for i in range(38)): break
# 名前を並べる選択肢は順番を固定する
fixed = {"d-gv1-05": 2}
for k, (rid, want) in enumerate([(r[0], fixed.get(r[0])) for r in RAW]):
    if want is not None and pos[k] != want:
        j = next(j for j in range(40) if pos[j] == want and j != k)
        pos[j], pos[k] = pos[k], pos[j]

questions, hints = [], {}
for (i, q, ok, wrong, exp, service, diff, tags, hint, note), p in zip(RAW, pos):
    exp += G['EXT'].get(i, '')
    items = [(G['REP'].get(c, c), w) for c, w in wrong]; items.insert(p, (ok, None))
    questions.append({"id": i, "question": q, "choices": [c for c, _ in items], "correctAnswers": [p],
        "explanation": exp, "wrongChoiceExplanations": {str(n): w for n, (_, w) in enumerate(items) if n != p},
        "domain": "gov", "service": service, "difficulty": diff, "tags": tags, "beginnerNote": note})
    hints[i] = hint

glossary = [
 {"term": "コーポレートガバナンス", "explanation": "利害関係者の立場を踏まえ、経営を監督し規律する仕組み。企業統治。"},
 {"term": "内部統制", "explanation": "目的達成のため業務に組み込み、組織の全員で実行する仕組み。"},
 {"term": "証跡", "explanation": "いつ誰が何をしたかを、後から確かめられる記録。"},
 {"term": "職務分掌", "explanation": "申請や承認などの役割を分け、相互に牽制させること。"},
 {"term": "IT全般統制", "explanation": "変更管理や運用、権限管理など、業務システムの土台を支える統制。"},
 {"term": "合理的な保証", "explanation": "相当の確かさはあるが、問題が起こる可能性は残る水準の保証。"},
]
out = {"lesson": G["LESSON"], "questions": questions, "cards": {"id": "l-gv1", "units": G["UNITS"]},
       "hints": hints, "glossary": glossary}
path = os.path.join(D, '..', 'l-gv1.json')
with open(path, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# 追加の点検
body = ''.join(s['body'] for s in out['lesson']['sections'])
print('本文', len(body), '節', len(out['lesson']['sections']), 'summary', len(out['lesson']['summary']))
print('問題', len(questions), dict(sorted(collections.Counter(pos).items())))
longest = [q['id'] for q in questions if len(q['choices'][q['correctAnswers'][0]]) > max(len(c) for n, c in enumerate(q['choices']) if n != q['correctAnswers'][0])]
print('正解が単独で最長', len(longest), longest)
for q in questions:
    ok = q['choices'][q['correctAnswers'][0]]
    ls = [len(c) for c in q['choices']]
    if max(ls) - min(ls) > 8: print('長さ差', q['id'], ls, q['correctAnswers'])
    if any(ok in w for w in q['wrongChoiceExplanations'].values()): print('×の理由に正解', q['id'])
    n = len(q['explanation'])
    if not 80 <= n <= 220: print('解説字数', q['id'], n)
    h = len(hints[q['id']])
    if not 15 <= h <= 90: print('ヒント字数', q['id'], h)
    if q['beginnerNote'] and len(q['beginnerNote']) > 40: print('note長い', q['id'])
for u in out['cards']['units']:
    if len(u['goal']) > 40: print('goal長い', u['title'])
    for c in u['cards']:
        if c['t'] == 'point':
            if len(c['body']) > 150 or len(c.get('ex', '')) > 80 or len(c['head']) > 16: print('card長い', c['head'])
            if c['body'].count('\n') > 3: print('card行数', c['head'], c['body'].count('\n') + 1)
for g in glossary:
    if len(g['explanation']) > 60: print('glossary長い', g['term'])
