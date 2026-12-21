# l-st8 追加ドリルの計算問題の確かめ（qd-st8-01/02/03/04/05/06/08）
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = {q['id']: q for q in json.load(open(os.path.join(D, '..', 'drill_out', 'l-st8.json'), encoding='utf-8'))['questions']}
def ans(i): q = Q[i]; return q['choices'][q['correctAnswers'][0]]
r = lambda x: round(x, 1)
f10 = [0.91, 0.83, 0.75]
# 01: 2年後110万円 × 0.83 = 91.3 > 90 → 2年後が有利（約91万円）
assert r(110 * 0.83) == 91.3 and 110 * 0.83 > 90 and round(110 * 0.83 * 0.83) == 76
assert ans('qd-st8-01').startswith('2年後の110万円が有利。今の価値に直すと約91万円')
# 02: 純額100万円×3年 − 200
assert r((120 - 20) * sum(f10) - 200) == 49.0 and ans('qd-st8-02') == '49万円'
assert r(120 * sum(f10) - 200) == 98.8 and r(120 * sum(f10) - 200 - 60) == 38.8
# 03: 1年後100万円、3年後200万円
assert r(100 * 0.91 + 200 * 0.75) == 241.0 and ans('qd-st8-03') == '241万円'
assert r(100 * 0.91 + 200 * 0.83) == 257.0 and r(100 * 0.75 + 200 * 0.75) == 225.0
# 04: 今150、1年後−20、2・3年後+120
npv = -150 - 20 * 0.91 + 120 * 0.83 + 120 * 0.75
assert r(npv) == 21.4 and ans('qd-st8-04') == '21.4万円'
assert r(-150 - 20 + 120 * 0.83 + 120 * 0.75) == 19.6 and r(-150 + 120 * 0.83 + 120 * 0.75) == 39.6
# 05: 収入だけの案はNPVが割引率に対して単調減少 → 9%でプラスならIRR>9%（例で確認）
def NPV(rate, cf): return sum(c / (1 + rate) ** t for t, c in enumerate(cf))
def IRR(cf, lo=-0.99, hi=10):
    for _ in range(200):
        m = (lo + hi) / 2
        if NPV(m, cf) > 0: lo = m
        else: hi = m
    return m
cf5 = [-100, 40, 40, 40]
assert NPV(0.06, cf5) > NPV(0.09, cf5) > 0 and IRR(cf5) > 0.09 and ans('qd-st8-05') == '9%より高い'
# 06: 初期249、100×3 → 係数和249、IRR≒10%
assert r(100 * sum(f10)) == 249.0 and abs(IRR([-249, 100, 100, 100]) - 0.10) < 0.005 and ans('qd-st8-06') == '約10%'
assert round(51 / 3 / 249 * 100) == 7 and round(51 / 300 * 100) == 17 and round(51 / 249 * 100) == 20
# 08: ROI同じ、NPV A>B
a = 70 * 0.91 + 50 * 0.83 - 100; b = 50 * 0.91 + 70 * 0.83 - 100
assert r(a) == 5.2 and r(b) == 3.6 and (70 + 50) == (50 + 70)
assert ans('qd-st8-08') == '単純なROIでは差が出ないが、NPVではA案が上回る'
# 09: 2年複利 121 > 120
assert r(100 * 1.1 * 1.1) == 121.0
print('OK')
