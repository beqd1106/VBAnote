import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
W = os.path.dirname(os.path.abspath(__file__))
def load(name):
    ns = {}
    with open(os.path.join(W, name), encoding='utf-8') as f:
        exec(compile(f.read(), name, 'exec'), ns)
    return ns
s = load('sections.py'); qs = load('questions.py'); c = load('cards.py')

a = load('adds.py')
for i, t in a['BODY'].items():
    s['S'][i]['body'] += '\n' + '\n'.join(t)

questions, hints = [], {}
for x in qs['Q']:
    qid = f"{x['kind']}-lw1-{x['no']:02d}"
    choices = [w[0] for w in x['wrongs']]
    choices.insert(x['pos'], x['right'])
    why = [w[1] for w in x['wrongs']]
    why.insert(x['pos'], None)
    questions.append({"id": qid, "question": x['question'], "choices": choices, "correctAnswers": [x['pos']],
        "explanation": x['expl'] + a['EXPL'].get(qid, ''), "wrongChoiceExplanations": {str(i): t for i, t in enumerate(why) if t},
        "domain": "law", "service": x['service'], "difficulty": x['diff'], "tags": x['tags'], "beginnerNote": x['note']})
    hints[qid] = x['hint']

lesson = dict(s['LESSON'], sections=s['S'])
data = {"lesson": lesson, "questions": questions, "cards": {"id": "l-lw1", "units": c['U']},
        "hints": hints, "glossary": c['G']}
with open(os.path.join(W, '..', 'l-lw1.json'), 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print('本文', sum(len(x['body']) for x in s['S']), '字')
for q in questions:
    n = [len(t) for t in q['choices']]; k = q['correctAnswers'][0]
    if n[k] > 1.4 * sorted(n[:k] + n[k+1:])[-1] or len(q['explanation']) < 80 or len(q['explanation']) > 220:
        print('確認', q['id'], n, k, len(q['explanation']))
