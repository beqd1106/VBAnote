# l-se5 組立て： python -I _build_l-se5.py （out フォルダで実行）
import json, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '_parts_l-se5'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS

LID, AB, DOM = 'l-se5', 'se5', 'security'
# 正解位置（各10問）。乱数で決めて固定
pos = [0, 1, 2, 3] * 10
random.Random(55).shuffle(pos)

questions, hints = [], {}
allq = [('b', i + 1, q) for i, q in enumerate(QB)] + [('q', i + 1, q) for i, q in enumerate(QQ)] + [('d', i + 1, q) for i, q in enumerate(QD)]
assert len(allq) == 40, len(allq)
for k, (kind, n, q) in enumerate(allq):
    qid = f'{kind}-{AB}-{n:02d}'
    p = pos[k]
    wrongs = list(q['w'])
    choices, wexp = [], {}
    wi = 0
    for i in range(4):
        if i == p:
            choices.append(q['c'])
        else:
            choices.append(wrongs[wi][0]); wexp[str(i)] = wrongs[wi][1]; wi += 1
    diff = 1 if kind == 'b' else (2 if kind == 'q' else 3)
    if kind == 'b' and n > 10: diff = 2
    if kind == 'q' and n > 8: diff = 3
    questions.append({
        'id': qid, 'question': q['q'], 'choices': choices, 'correctAnswers': [p],
        'explanation': q['e'], 'wrongChoiceExplanations': wexp, 'domain': DOM,
        'service': q['s'], 'difficulty': diff, 'tags': q['t'],
        'beginnerNote': q.get('n') if kind == 'b' else None,
    })
    hints[qid] = q['h']

units = []
for title, goal, cs in UNITS:
    cards = []
    for c in cs:
        if c[0] == 'Q':
            cards.append({'t': 'quiz', 'q': c[1]})
        else:
            d = {'t': 'point', 'head': c[1], 'body': c[2]}
            if len(c) > 3: d['ex'] = c[3]
            cards.append(d)
    units.append({'title': title, 'goal': goal, 'cards': cards})

out = {
    'lesson': {
        'id': LID, 'title': '攻撃の経路と検知', 'domain': DOM, 'estimatedMinutes': 18,
        'summary': 'ビジネスメール詐欺や二重脅迫、サイバーキルチェーン、ログインやWeb閲覧・通信を悪用する攻撃、サイドチャネル攻撃と敵対的サンプルを区別し、マルウェアの検知手法と誤検知の種類を学びます。',
        'sections': [{'heading': h, 'body': b} for h, b in SECTIONS],
    },
    'questions': questions,
    'cards': {'id': LID, 'units': units},
    'hints': hints,
    'glossary': [
        {'term': 'ビジネスメール詐欺（BEC）', 'explanation': '取引先や経営者になりすましたメールで、偽の口座へ送金させる詐欺です'},
        {'term': '二重脅迫', 'explanation': 'データの暗号化に加え、盗んだ情報の公開でも脅して金銭を求めるランサムウェアの手口です'},
        {'term': 'サイバーキルチェーン', 'explanation': '攻撃者の行動を偵察から目的の実行までの段階に分けたモデルです'},
        {'term': 'MITB攻撃', 'explanation': '端末に感染したマルウェアがブラウザ内で取引内容を盗み見たり書き換えたりする攻撃です'},
        {'term': 'ビヘイビア法', 'explanation': '検査対象を実際に動かし、不審な振る舞いでマルウェアを判定する検知手法です'},
        {'term': 'フォールスネガティブ', 'explanation': '実際の攻撃やマルウェアを見逃し、正常として通してしまう検知の誤りです'},
    ],
}
with open(os.path.join(HERE, LID + '.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
# 自己チェック用の数字
body = sum(len(b) for _, b in SECTIONS)
print('本文', body, [len(b) for _, b in SECTIONS])
from collections import Counter
print('正解位置', Counter(pos))
for q in questions:
    e = len(q['explanation'])
    ws = [len(v) for v in q['wrongChoiceExplanations'].values()]
    if not (80 <= e <= 180) or min(ws) < 25 or max(ws) > 80: print(q['id'], '解説', e, '×', ws)
for u in units:
    for c in u['cards']:
        if c['t'] == 'point' and (len(c['body']) > 150 or len(c['head']) > 16): print('card', c['head'], len(c['head']), len(c['body']))
for k, v in hints.items():
    if len(v) > 90: print('hint', k, len(v))
