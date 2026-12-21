# l-dv1 追加ドリルの計算問題を確かめる（qd-dv1-03 / 04）
import itertools, json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

# qd-dv1-03 if (A and B and C)：判定条件網羅の最少件数と複数条件網羅の件数の差
combos = list(itertools.product([True, False], repeat=3))
def decision(c): return all(c)
# 判定条件網羅：判定全体の真と偽が両方出る最少の組（総当たり）
dc_min = min(k for k in range(1, 9)
             for sub in itertools.combinations(combos, k)
             if {decision(c) for c in sub} == {True, False})
mc = len(combos)  # 複数条件網羅：条件の真偽の全組合せ
assert dc_min == 2 and mc == 8 and mc - dc_min == 6
# 誤答の根拠：2条件なら 4-2=2、条件数を引くと 8-3=5、判定条件網羅を1件とすると 8-1=7
assert 2 ** 2 - 2 == 2 and mc - 3 == 5 and mc - 1 == 7

# qd-dv1-04 不具合密度：A 40キロ行 50件、B 16キロ行 24件
a, b = 50 / 40, 24 / 16
assert a == 1.25 and b == 1.5 and b > a
assert round(40 / 50, 2) == 0.8 and round(16 / 24, 2) == 0.67

# 保存済みファイルの正解と一致するか
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'drill_out', 'l-dv1.json')
Q = {q['id']: q for q in json.load(open(p, encoding='utf-8'))['questions']}
def ans(i): q = Q[i]; return q['choices'][q['correctAnswers'][0]]
assert ans('qd-dv1-03') == '6件'
assert ans('qd-dv1-04') == 'Bで1.5件'
print('verify OK')
