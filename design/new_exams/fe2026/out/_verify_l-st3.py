# l-st3 追加ドリルの計算問題の検算（qd-st3-05, qd-st3-06）
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
Q = {q['id']: q for q in json.load(open(os.path.join(D, '..', 'drill_out', 'l-st3.json'), encoding='utf-8'))['questions']}

# qd-st3-05 回収期間を3年にする変更（単純回収期間 = 初期費用 ÷ (削減額 − 運用費)）
def pb(init, run, save): return init / (save - run)
base = dict(init=1500, run=200, save=500)
assert pb(**base) == 5
opts = {'初期費用を1,000万円に抑える': dict(base, init=1000),
        '年間の削減額を600万円に増やす': dict(base, save=600),
        '年間の削減額を700万円に増やす': dict(base, save=700),
        '年間の運用費を50万円に抑える': dict(base, run=50)}
hit = [k for k, v in opts.items() if abs(pb(**v) - 3) < 1e-9]
print({k: round(pb(**v), 2) for k, v in opts.items()})
assert hit == ['年間の削減額を700万円に増やす']
q = Q['qd-st3-05']
assert q['choices'] == list(opts) and q['choices'][q['correctAnswers'][0]] == hit[0]

# qd-st3-06 最低価格方式と総合評価方式
co = {'P': (85, 5000), 'Q': (70, 4000), 'R': (95, 8000), 'S': (75, 4400)}
lo = min(p for _, p in co.values())
cheapest = min(co, key=lambda k: co[k][1])
score = {k: t * 0.6 + (lo / p * 100) * 0.4 for k, (t, p) in co.items()}
best = max(score, key=score.get)
print({k: round(v, 2) for k, v in score.items()})
assert cheapest == 'Q' and best == 'P'
assert round(score['P'], 1) == 83.0 and round(score['Q'], 1) == 82.0 and round(score['R'], 1) == 77.0 and round(score['S'], 1) == 81.4
q = Q['qd-st3-06']
assert q['choices'][q['correctAnswers'][0]] == '最低価格方式ではQ社、総合評価方式ではP社'
print('verify OK')
