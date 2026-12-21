# l-mg1 追加ドリルの計算問題の検算
import json, os
from fractions import Fraction as F

def longest(tasks):
    """tasks: {name:(days,[preds])} -> (total, ES dict, LS dict, paths)"""
    es = {}
    def ef(n):
        if n not in es:
            d, p = tasks[n]
            es[n] = max([ef(x) for x in p], default=0)
        return es[n] + tasks[n][0]
    total = max(ef(n) for n in tasks)
    succ = {n: [m for m in tasks if n in tasks[m][1]] for n in tasks}
    lf = {}
    def lfin(n):
        if n not in lf:
            lf[n] = min([lfin(m) - tasks[m][0] for m in succ[n]], default=total)
        return lf[n]
    ls = {n: lfin(n) - tasks[n][0] for n in tasks}
    return total, es, ls

def paths(tasks):
    succ = {n: [m for m in tasks if n in tasks[m][1]] for n in tasks}
    res = []
    def go(n, acc):
        if not succ[n]: res.append(acc + [n]); return
        for m in succ[n]: go(m, acc + [n])
    for n in tasks:
        if not tasks[n][1]: go(n, [])
    return {'→'.join(p): sum(tasks[x][0] for x in p) for p in res}

d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'drill_out', 'l-mg1.json'), encoding='utf-8'))
Q = {q['id']: q for q in d['questions']}
ans = lambda i: Q[i]['choices'][Q[i]['correctAnswers'][0]]

# 01 クリティカルパス
t1 = {'A': (3, []), 'D': (4, []), 'B': (5, ['A']), 'C': (2, ['A']), 'E': (6, ['A', 'D']), 'F': (3, ['B', 'C', 'E'])}
p1 = paths(t1); print(p1)
assert p1 == {'A→B→F': 11, 'A→C→F': 8, 'A→E→F': 12, 'D→E→F': 13}
assert ans('qd-mg1-01') == max(p1, key=p1.get) == 'D→E→F'

# 02 非クリティカル作業の遅れ
t2 = {'P': (4, []), 'Q': (6, ['P']), 'R': (3, ['P']), 'S': (2, ['R']), 'T': (3, ['Q', 'S'])}
base, es, ls = longest(t2)
assert base == 13 and ls['S'] - es['S'] == 1
t2b = dict(t2); t2b['S'] = (5, ['R'])
assert ans('qd-mg1-02') == f'{longest(t2b)[0] - base}日' == '2日'

# 03 クラッシングの効果
t3 = {'A': (5, []), 'B': (6, ['A']), 'C': (4, ['A']), 'D': (3, ['B', 'C'])}
assert longest(t3)[0] == 14
t3b = dict(t3); t3b['B'] = (3, ['A'])
assert ans('qd-mg1-03') == f'{longest(t3b)[0]}日' == '12日'

# 04 CPI
BAC = 3000; PV = BAC * F(40, 100); EV = BAC * F(30, 100); AC = 1000
assert (PV, EV) == (1200, 900)
cpi = EV / AC
assert ans('qd-mg1-04') == f'{float(cpi):.2f}' == '0.90'
others = {f'{float(EV/PV):.2f}', f'{float(AC/EV):.2f}', f'{float(AC/PV):.2f}'}
assert others == {'0.75', '1.11', '0.83'}

# 05 必要人数
work = F(360, 12); assert work == 30
assert ans('qd-mg1-05') == f'{int(work / 6)}人' == '5人'
assert '72人' in Q['qd-mg1-05']['choices'] and 12 * 6 == 72 and 360 // 6 == 60

print('all OK')
