# l-al5 追加ドリル qd-al5-01〜10 の答えを Python で確かめる（配列は1始まりを0始まりに直して追う）
# 実行: python -I out/_verify_l-al5_drill.py
import json, os
D = os.path.dirname(os.path.abspath(__file__))
ans = {}

# 01: for (i を 3 から 20 まで 4 ずつ増やす) s ← s + i
s = sum(range(3, 21, 4)); ans['qd-al5-01'] = str(s)
assert s == 55 and s + 23 == 78 and s - 19 == 36 and len(range(3, 21, 4)) == 5

# 02: k ← 100; while (k > 0) k ← k ÷ 3 の商 … 判定回数
k, judge, body = 100, 0, 0
while True:
    judge += 1
    if not k > 0: break
    k //= 3; body += 1
ans['qd-al5-02'] = str(judge)
assert (judge, body) == (6, 5)

# 03: 2分探索（等しくても止めない形）重複あり
a = [2, 5, 5, 5, 8, 11]; key = 5; lo, hi = 1, 6; first_mid = None
while lo <= hi:
    mid = (lo + hi) // 2
    if first_mid is None: first_mid = mid
    if a[mid - 1] < key: lo = mid + 1
    else: hi = mid - 1
ans['qd-al5-03'] = str(lo)
assert lo == 2 and hi == 1 and first_mid == 3

# 04: < と ≦ の取り違え（1 から n までの合計）
def tot(init_s=0, init_i=1, le=False, inc_first=False):
    n, i, s = 5, init_i, init_s
    while (i <= n) if le else (i < n):
        if inc_first: i += 1; s += i
        else: s += i; i += 1
    return s
assert tot() == 10 and tot(le=True) == 15 and tot(init_s=1) == 11 and tot(init_i=0) == 10 and tot(inc_first=True) == 14
ans['qd-al5-04'] = 'while の条件を i ≦ n に変える'

# 05: 出力してから呼び、戻ってからも出力
out = []
def r(n):
    if n > 0:
        out.append(n); r(n - 2); out.append(n)
r(5); ans['qd-al5-05'] = '、'.join(map(str, out))
assert out == [5, 3, 1, 1, 3, 5]

# 06: スタック（キューなら 1、2、3、4）
st, out, q, outq = [], [], [], []
for i in range(1, 7):
    st.append(i); q.append(i)
    if i % 3 == 0:
        out += [st.pop(), st.pop()]; outq += [q.pop(0), q.pop(0)]
ans['qd-al5-06'] = '、'.join(map(str, out))
assert out == [3, 2, 6, 5] and outq == [1, 2, 3, 4] and st == [1, 4]

# 07: 8ビット符号なし (45 << 3) >> 3
x = 45; t = (x << 3) & 0xFF; y = t >> 3
ans['qd-al5-07'] = str(y)
assert t == 104 and y == 13 and x >> 3 == 5

# 08: 16進数の文字列 "2C"（表 h から前にある文字数を桁の値にする）
h = "0123456789ABCDEF"; s = "2C"; v = 0; pos = []
for c in s:
    d = 0
    while h[d] != c: d += 1   # h[d + 1]（1始まり）を0始まりで追う
    pos.append(d); v = v * 16 + d
ans['qd-al5-08'] = str(v)
assert pos == [2, 12] and v == 44
assert 2 * 10 + 12 == 32 and 3 * 16 + 13 == 61 and 12 * 16 + 2 == 194

# 09: 入れ子の for と if の回数
inner = outer = cnt = 0; after2 = None
for i in range(1, 5):
    outer += 1
    for j in range(i, 5):
        inner += 1
        if (i + j) % 2 == 0: cnt += 1
    if i == 2: after2 = cnt
assert (inner, outer, cnt, after2) == (10, 4, 6, 4)
ans['qd-al5-09'] = 'c ← c + 1 が実行される回数は 10 回である'

# 10: 逆順にする穴埋め（n = 6）
def rv(end):
    a = [1, 2, 3, 4, 5, 6]; n = 6
    for i in range(1, end + 1):
        a[i - 1], a[n - i] = a[n - i], a[i - 1]
    return a
assert rv(6 // 2) == [6, 5, 4, 3, 2, 1]
assert rv(6) == [1, 2, 3, 4, 5, 6]
assert rv(6 - 1) == [6, 2, 3, 4, 5, 1]
assert rv(6 // 2 + 1) == [6, 5, 3, 4, 2, 1]
ans['qd-al5-10'] = 'n ÷ 2 の商'

# 出力ファイルの正解と照合
p = os.path.join(D, '..', 'drill_out', 'l-al5.json')
if os.path.exists(p):
    d = json.load(open(p, encoding='utf-8'))
    for q in d['questions']:
        got = q['choices'][q['correctAnswers'][0]]
        assert got == ans[q['id']], (q['id'], got, ans[q['id']])
    print('drill_out と照合 OK', len(d['questions']))
print('all asserts OK')
