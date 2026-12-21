# l-st6 追加ドリルの計算確認（qd-st6-01, 03, 07）と、他問の数値の裏づけ
import math, json, os

# qd-st6-01: 1日25個・調達6日・発注点180 → 安全在庫
use = 25 * 6
assert use == 150 and 180 - use == 30
assert 180 - 25 == 155 and 180 + use == 330

# qd-st6-03: D=3600, S=500, H=10
D, S, Hc = 3600, 500, 10
def total(q): return D / q * S + q / 2 * Hc
eoq = math.sqrt(2 * D * S / Hc)
assert eoq == 600
assert total(600) == 6000                    # 正解
assert D / 600 * S == 3000 and 600 / 2 * Hc == 3000   # 片方だけ
assert D / 600 * S + 600 * Hc == 9000        # 平均在庫をQにした誤り
assert total(300) == 7500                    # 300個ずつ
for q in range(50, 3601, 10): assert total(q) >= total(600)

# qd-st6-05: 支持度0.002 → 0.2%
assert abs(0.002 * 100 - 0.2) < 1e-12

# qd-st6-06: 例の数（取引1000, X200, Y250, 両方100）で、Yの件数で割ると Y⇒X の信頼度
assert 100 / 250 == 0.4  # 牛乳⇒パン

# qd-st6-07: X 0.3, Y 0.2, 両方 0.12
lift = 0.12 / (0.3 * 0.2)
conf = 0.12 / 0.3
assert abs(lift - 2.0) < 1e-9 and abs(conf - 0.4) < 1e-9
assert abs(conf / 0.2 - 2.0) < 1e-9
assert abs(0.12 / 0.2 - 0.6) < 1e-9          # 逆向きの信頼度

# qd-st6-10: c=0 で n を増やすと合格確率は下がる（p=0.1）
assert 0.9 ** 3 < 0.9 ** 2

# 正解番号の確認
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'drill_out', 'l-st6.json')
Q = {q['id']: q for q in json.load(open(p, encoding='utf-8'))['questions']}
ans = lambda i: Q[f'qd-st6-{i:02d}']['choices'][Q[f'qd-st6-{i:02d}']['correctAnswers'][0]]
assert ans(1) == '30個'
assert ans(3) == '6,000円'
assert ans(7) == '2.0'
print('qd-st6 all OK', eoq, round(lift, 3))
