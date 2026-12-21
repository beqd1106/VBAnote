# l-mg4 追加ドリルの計算問題の確かめ（qd-mg4-06/07/08/09）
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = {q['id']: q for q in json.load(open(os.path.join(D, '..', 'drill_out', 'l-mg4.json'), encoding='utf-8'))['questions']}
def ans(i): q = Q[i]; return q['choices'][q['correctAnswers'][0]]
ch = lambda n: n * (n - 1) // 2
# 06: A8 -(FS,lag1)-> B5 -(FS,lead2)-> C4
assert 8 + 1 + 5 - 2 + 4 == 16 and ans('qd-mg4-06') == '16日'
# 07: 10人 -> 5人×2チーム＋代表どうし1本
assert ch(10) == 45 and ch(5) * 2 + ch(2) == 21 and ans('qd-mg4-07') == '21本'
# 08: 元のCOCOMO（指数>1）で規模2倍 -> 工数は2倍超
for b in (1.05, 1.12, 1.20):
    a = 30 / 10 ** b
    assert a * 20 ** b > 60
assert ans('qd-mg4-08').endswith('60人月より多くなる')
# 09: PV累計の最終値＝コストベースライン（予備は含めない）
total, reserve = 12000, 1000
assert total - reserve == 11000 and ans('qd-mg4-09') == '1億1,000万円'
print('OK')
