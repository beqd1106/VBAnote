# -*- coding: utf-8 -*-
# python -I build.py で ../l-gv4.json を作る
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding='utf-8')
from sec import S
from qb import B
from qq import Q
from qd import D
from cards import U

POS = dict(b=[2, 0, 3, 1, 0, 3, 1, 2, 3, 0, 2, 1, 3, 0, 2],
           q=[1, 3, 0, 2, 1, 3, 2, 0, 3, 1, 2, 0, 1, 3, 2],
           d=[0, 2, 1, 3, 1, 0, 2, 3, 1, 2])
qs, hints = [], dict()
for pre, rows in (('b', B), ('q', Q), ('d', D)):
    for i, (text, ok, ex, wr, sv, tags, hint, note, diff) in enumerate(rows):
        qid = '%s-gv4-%02d' % (pre, i + 1)
        a = POS[pre][i]
        ch = [w for w, _ in wr]
        ch.insert(a, ok)
        qs.append(dict(id=qid, question=text, choices=ch, correctAnswers=[a], explanation=ex,
                       wrongChoiceExplanations=dict(sorted((str(ch.index(w)), r) for w, r in wr)),
                       domain="gov", service=sv, difficulty=diff, tags=tags, beginnerNote=note))
        hints[qid] = hint

G = [dict(term=t, explanation=e) for t, e in [
    ("PDCA", "計画・実行・評価・改善を繰り返して、仕事を良くしていく考え方。"),
    ("CISO", "最高情報セキュリティ責任者。情報セキュリティの方針と対策を全社で統括する。"),
    ("損益分岐点", "売上高と費用が等しくなり、利益がゼロになる点。"),
    ("貸借対照表", "ある時点の資産・負債・純資産の状態を表す財務諸表。"),
    ("パレート図", "項目を多い順に並べて累積割合を重ね、重点を決める図。"),
    ("デルファイ法", "専門家の匿名回答を集計して返し、繰り返して意見をまとめる方法。")]]

lesson = dict(id="l-gv4", title="経営・会計と業務分析", domain="gov", estimatedMinutes=15,
              summary="PDCAと経営層の役割、人材育成、利益と損益分岐点、財務諸表、業務分析の道具を学びます。経営の数字や方針を、部門の改善と上位者への相談につなげます。",
              sections=S)
out = dict(lesson=lesson, questions=qs, cards=dict(id="l-gv4", units=U), hints=hints, glossary=G)
with open(os.path.join(HERE, '..', 'l-gv4.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# 追加の点検
print('body', sum(len(s['body']) for s in S), 'summary', len(lesson['summary']))
longest = []
for q in qs:
    a = q['correctAnswers'][0]
    c = q['choices']
    n = [len(x) for x in c]
    if n[a] == max(n) and n.count(max(n)) == 1:
        longest.append((q['id'], n, a))
    for t in q['wrongChoiceExplanations'].values():
        if c[a] in t:
            print('wrong-has-answer', q['id'], c[a])
print('correct-strictly-longest', len(longest))
for x in longest:
    print('  ', x)
for un in U:
    for c in un['cards']:
        if c['t'] == 'point' and (len(c['body']) > 150 or len(c.get('ex', '')) > 80):
            print('card', c['head'], len(c['body']))
print('calc', 200000 / (1000 - 600), 200000 / (1 - 600 / 1000), 280000 / 400, 1000 - 600 - 250)
print('q07', 800 - 500 - 180, 800 - 500, 800 - 180, 800 - (500 - 180))
print('q08', 300000 / (1500 - 900), 300000 / 1500, 300000 / 900, 300000 / (1500 + 900))
print('d04', 540000 / 1200, 480000 / 1200, 540000 / 2000, 540000 / 800)
print('d05', 400000 / (3000 - 2000), 400000 / (3000 - 1950), 400000 / 3000, 400000 / 2000)
