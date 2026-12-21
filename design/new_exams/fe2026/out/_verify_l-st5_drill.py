# l-st5 追加ドリルの計算問題（qd-st5-04・06・09・10）の答えを確かめる
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = {q['id']: q for q in json.load(open(os.path.join(D, '..', 'drill_out', 'l-st5.json'), encoding='utf-8'))['questions']}
def ans(i): q = Q[i]; return q['choices'][q['correctAnswers'][0]]

# qd-st5-04 リテンション率：年初2,000人のうち1,700人が継続（途中入会300人は除く）
r = 1700 / 2000 * 100
assert r == 85 and ans('qd-st5-04') == '85％'
assert round(300 / 2000 * 100) == 15 and round(1700 / 2300 * 100) == 74 and round(2000 / 2000 * 100) == 100

# qd-st5-09 アフィリエイト：成果は購入のみ 800円×50件
pay = 800 * 50
assert pay == 40000 and ans('qd-st5-09') == '40,000円'
assert 800 * 80 == 64000 and 800 * 30 == 24000 and 800 * 2500 == 2000000

# qd-st5-10 CVR 4％・購入12件→18件に必要なクリック増
now = 12 / 0.04; need = 18 / 0.04
assert round(now) == 300 and round(need) == 450
assert round(need - now) == 150 and ans('qd-st5-10') == '150件'
assert 18 - 12 == 6 and 18 * 4 == 72
# qd-st5-06 自社CVR 4/50=8％、同業 12/600=2％ → 割合は自社が4倍高く、見劣りは訪問数（SEOが正解）
own = 4 / 50 * 100; peer = 12 / 600 * 100
assert round(own) == 8 and round(peer) == 2 and round(own / peer) == 4 and 50 < 600
assert Q['qd-st5-06']['correctAnswers'] == [0] and '上位' in ans('qd-st5-06')
print('all ok')
