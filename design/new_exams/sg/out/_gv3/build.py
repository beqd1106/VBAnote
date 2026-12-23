# -*- coding: utf-8 -*-
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding='utf-8')
from sec import SECTIONS
from qb import B
from qq import Q
from qd import D
from cards import UNITS
from ext import E, BODY
SECTIONS = [(h, b + ('\n' + BODY[i] if i in BODY else '')) for i, (h, b) in enumerate(SECTIONS)]

assert (len(B), len(Q), len(D)) == (15, 15, 10)
assert abs((600 - 3) / 600 * 100 - 99.5) < 1e-9 and (200 - 4) / 200 * 100 == 98

pos = [i % 4 for i in range(40)]
random.Random(33).shuffle(pos)
questions, hints = [], {}
rows = [('b', i + 1, r) for i, r in enumerate(B)] + [('q', i + 1, r) for i, r in enumerate(Q)] + [('d', i + 1, r) for i, r in enumerate(D)]
for k, (kind, n, r) in enumerate(rows):
    text, ok, wrongs, reasons, exp, service, tags, diff, note, hint = r
    qid = f'{kind}-gv3-{n:02d}'
    p = pos[k]
    choices = list(wrongs); choices.insert(p, ok)
    others = [i for i in range(4) if i != p]
    questions.append({"id": qid, "question": text, "choices": choices, "correctAnswers": [p],
        "explanation": exp + E[qid], "wrongChoiceExplanations": {str(i): reasons[j] for j, i in enumerate(others)},
        "domain": "gov", "service": service, "difficulty": diff, "tags": tags, "beginnerNote": note})
    hints[qid] = hint

glossary = [
 {"term": "SLA", "explanation": "サービスの品質水準などを、提供者と利用者が合意して記した文書。"},
 {"term": "インシデント管理", "explanation": "サービスの中断や品質低下から早く回復させ、業務への影響を抑える活動。"},
 {"term": "問題管理", "explanation": "インシデントの根本原因を調べ、繰り返さないようにする活動。"},
 {"term": "エスカレーション", "explanation": "自分で解決や判断ができない事柄を、専門の担当や上位者へ引き継ぐこと。"},
 {"term": "事業影響度分析（BIA）", "explanation": "業務が止まった場合の影響を調べ、復旧の優先順と目標時間を決める分析。"},
]
data = {
 "lesson": {"id": "l-gv3", "title": "サービスマネジメントと事業継続", "domain": "gov", "estimatedMinutes": 18,
   "summary": "SLAとサービスレベル管理、変更・構成・リリース、サービスデスクとインシデント・問題の管理、可用性と事業継続を、部門のリーダーの場面で学びます。",
   "sections": [{"heading": h, "body": b} for h, b in SECTIONS]},
 "questions": questions,
 "cards": {"id": "l-gv3", "units": UNITS},
 "hints": hints,
 "glossary": glossary,
}
out = os.path.join(HERE, '..', 'l-gv3.json')
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

body = ''.join(b for _, b in SECTIONS)
print('本文', len(body))
longest = [q['id'] for q in questions if all(len(q['choices'][q['correctAnswers'][0]]) > len(c) for i, c in enumerate(q['choices']) if i != q['correctAnswers'][0])]
print('正解が単独で最長', len(longest), longest)
for q in questions:
    l = [len(c) for c in q['choices']]; a = l[q['correctAnswers'][0]]
    o = sorted(x for i, x in enumerate(l) if i != q['correctAnswers'][0])
    if a - o[-1] >= 5 or o[0] - a >= 5: print('長さ差', q['id'], a, o)
    if not 80 <= len(q['explanation']) <= 220: print('解説の長さ', q['id'], len(q['explanation']))
for k, h in hints.items():
    if not 15 <= len(h) <= 90: print('ヒント', k, len(h))
for g in glossary:
    if len(g['explanation']) > 60: print('用語', g['term'])
for u in UNITS:
    if len(u['goal']) > 40: print('goal', u['title'])
    for c in u['cards']:
        if len(c.get('ex', '')) > 80: print('ex', c['head'])
