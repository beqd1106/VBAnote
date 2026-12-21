# l-th7 追加ドリル（qd-th7-01〜10）の計算・答えの確認
import json, os
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, '..', 'drill_out', 'l-th7.json'), encoding='utf-8'))
Q = {q['id']: q for q in d['questions']}
def ans(i): q = Q[f'qd-th7-{i:02d}']; return q['choices'][q['correctAnswers'][0]]
# 01: 不良品=1 → p は不良品の確率、良品は 1-p
p = 0.03; assert abs((1 - p) - 0.97) < 1e-12; assert ans(1) == '不良品となる確率'
# 02: 同じ確率・独立・複数回 → 二項分布
assert ans(2).startswith('不良率が同じ')
# 03: 1時間平均3件 → 30分は1.5件
assert 3 * 30 / 60 == 1.5; assert '1.5件' in ans(3)
# 04: 指数分布 密度 λe^{-λt} は t>=0 で単調減少
import math
lam = 0.5; f = [lam * math.exp(-lam * t) for t in (0, 1, 2, 5)]
assert all(a > b for a, b in zip(f, f[1:])); assert ans(4).startswith('0以上') and '短い' in ans(4)
# 05: 定性
assert '細かな特徴' in ans(5)
# 06: 相対度数
a, b = 40 / 200, 20 / 50; assert (a, b) == (0.2, 0.4)
assert ((200 - 40) / 200, (50 - 20) / 50) == (0.8, 0.6); assert ans(6) == 'Aは0.2、Bは0.4で、Bの方が割合は高い'
# 07: 四分位範囲
assert 20 - 8 == 12 and 14 - 10 == 4 and 12 > 4; assert '散らばり' in ans(7)
# 08: 定性
assert '1点' in ans(8)
# 09: 相対誤差（真の値基準）
true, meas = 80, 100; ae = abs(meas - true); assert ae == 20
assert ae / abs(true) * 100 == 25.0 and ae / meas * 100 == 20.0; assert ans(9) == 'Bさんの25％が正しく、Aさんは分母を誤った'
# 10: 点推定は1つの値
assert ans(10) == '平均通勤時間は42分と推定される'
print('all ok')
