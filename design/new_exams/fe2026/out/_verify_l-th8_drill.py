# l-th8 追加ドリルの計算問題の検算（qd-th8-01, qd-th8-02）
import json, os, math
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, '..', 'drill_out', 'l-th8.json'), encoding='utf-8'))
Q = {q['id']: q for q in d['questions']}
def ans(i): q = Q[i]; return q['choices'][q['correctAnswers'][0]]
def num(s): return float(s.replace('毎秒', '').replace('メートル', '').replace('－', '-'))
# qd-th8-01: 偏差 = 目標値 - 測定値 → 目標値 = 測定値 + 偏差
target = 1.5 + (-0.3)
assert math.isclose(num(ans('qd-th8-01')), target)
assert math.isclose(1.5 - (-0.3), 1.8)
assert sum(math.isclose(num(c), target) for c in Q['qd-th8-01']['choices']) == 1
# qd-th8-02: 速さ = 往復距離 / 往復時間
v = 1.7 * 2 / 0.01
assert math.isclose(num(ans('qd-th8-02')), v) and math.isclose(v, 340)
assert math.isclose(1.7 / 0.01, 170) and math.isclose(3.4 * 2 / 0.01, 680) and math.isclose(1.7 / (0.01 * 2), 85)
assert sum(math.isclose(num(c), v) for c in Q['qd-th8-02']['choices']) == 1
print('all ok')
