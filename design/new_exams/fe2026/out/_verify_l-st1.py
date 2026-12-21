# l-st1 追加ドリルの計算問題を確かめる（qd-st1-01〜04）
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

# qd-st1-01 営業利益
sales, cogs, sga, nonop_in, nonop_out = 6000, 3600, 1500, 200, 100
gross = sales - cogs; op = gross - sga; ordinary = op + nonop_in - nonop_out
assert (gross, op, ordinary, op + nonop_in) == (2400, 900, 1000, 1100)

# qd-st1-02 損益分岐点（変動費率を売上と変動費から出す）
v = 1200 / 2000; fixed = 600
assert abs(v - 0.6) < 1e-9
assert round(fixed / (1 - v)) == 1500
assert round(fixed / v) == 1000 and 2000 - 1200 == 800 and round(fixed * (1 + v)) == 960

# qd-st1-03 定額法（残存価額あり）
assert (480 - 30) / 5 == 90 and 480 / 5 == 96 and (480 + 30) / 5 == 102 and 480 - 30 == 450

# qd-st1-04 自己資本比率と誤答の指標
assets, equity, rev, ni = 4000, 1000, 6000, 300
assert equity / assets * 100 == 25
assert ni / equity * 100 == 30 and ni / assets * 100 == 7.5 and rev / assets * 100 == 150

# 保存済みファイルの正解と一致するか
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'drill_out', 'l-st1.json')
Q = {q['id']: q for q in json.load(open(p, encoding='utf-8'))['questions']}
def ans(i): q = Q[i]; return q['choices'][q['correctAnswers'][0]]
assert ans('qd-st1-01') == '900万円'
assert ans('qd-st1-02') == '1,500万円'
assert ans('qd-st1-03') == '90万円'
assert ans('qd-st1-04') == '25％'
print('verify l-st1 OK')
