# l-mg5 追加ドリルの計算問題の検算（qd-mg5-01・04・06・09）
from fractions import Fraction as F
# qd-mg5-01: 40,000件中52件エラー、SLO 99.9%以上
r = 1 - F(52, 40000)
assert round(float(r) * 100, 2) == 99.87
assert r < F(999, 1000)          # 未達
assert round(52 / 40000 * 100, 2) == 0.13
# qd-mg5-04: 機器単位、保有40、38人が各1台＋うち5人がノートにも
devices = 38 + 5
assert devices - 40 == 3          # 3不足
assert 40 - 38 == 2               # 人数で数えた誤り
# qd-mg5-06: しきい値80%
srv = {'A': (40, 1.8), 'B': (60, 1.25), 'C': (56, 1.5), 'D': (30, 2.6)}
pred = {k: round(u * m, 2) for k, (u, m) in srv.items()}
assert pred == {'A': 72, 'B': 75, 'C': 84, 'D': 78}
assert [k for k, v in pred.items() if v > 80] == ['C']
# qd-mg5-09: 22:00開始 A30 → B40,C20並行 → C異常終了(20分時点)→復旧25→再実行20 → D15(BとCの後)
fmt = lambda m: f'{(m // 60) % 24}時{m % 60:02d}分'
t0 = 22 * 60
a = t0 + 30; b = a + 40; c = a + 20 + 25 + 20; d = max(b, c) + 15
assert fmt(d) == '23時50分'
assert fmt(max(b, a + 20) + 15) == '23時25分'      # 異常終了を無視
assert fmt(max(b, a + 20 + 25) + 15) == '23時30分' # 再実行を待たない
assert fmt(b + 25 + 20 + 15) == '0時10分'          # 復旧をBの後に直列で数えた
print('all ok')
