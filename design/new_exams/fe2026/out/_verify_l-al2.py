# l-al2 追加ドリル qd-al2-01〜10 の答えを、擬似言語どおりに Python で追って確かめる（添字は1始まりを再現）
import json, os, sys
sys.setrecursionlimit(1000)
def A(*xs): return [None] + list(xs)          # 1始まり配列

def ans(qid):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'drill_out', 'l-al2.json')
    if not os.path.exists(p): return None
    for q in json.load(open(p, encoding='utf-8'))['questions']:
        if q['id'] == qid: return q['choices'][q['correctAnswers'][0]]
    return None
def check(qid, val):
    a = ans(qid)
    print(qid, '計算値=', val, ' JSONの正解=', a)
    if a is not None: assert a == str(val), (qid, a, val)

# 01 添字が奇数の要素だけ合計
d = A(4, 7, 2, 9, 6); s = 0
for i in range(1, 6):
    if i % 2 == 1: s += d[i]
assert s == 12
assert d[2] + d[4] == 16 and 1 + 3 + 5 == 9 and sum(d[1:]) == 28
check('qd-al2-01', s)

# 02 最大値の位置（> なので同じ値では更新しない）
d = A(3, 9, 4, 9, 7); mx = d[1]; pos = 1
for i in range(2, 6):
    if d[i] > mx: mx = d[i]; pos = i
assert pos == 2
mx = d[1]; p2 = 1
for i in range(2, 6):
    if d[i] >= mx: mx = d[i]; p2 = i
assert p2 == 4
check('qd-al2-02', pos)

# 03 i > j の要素（左下の三角）の合計
m = [None, A(1, 5, 3), A(4, 2, 6), A(7, 8, 0)]
s = sum(m[i][j] for i in range(1, 4) for j in range(1, 4) if i > j)
assert s == 19
assert sum(m[i][j] for i in range(1, 4) for j in range(1, 4) if i < j) == 14
assert sum(m[i][i] for i in range(1, 4)) == 3
assert sum(m[i][j] for i in range(1, 4) for j in range(1, 4)) == 36
check('qd-al2-03', s)

# 04 隣り合う同じ文字の組を数える
st = "mississippi"; s1 = [None] + list(st); c = 0
for i in range(1, 11):
    if s1[i] == s1[i + 1]: c += 1
assert c == 3 and st.count('s') == 4 and len(st) == 11
check('qd-al2-04', c)

# 05 2分探索で mid が取る値の並び
a = A(3, 6, 9, 12, 15, 18, 21, 24); lo, hi = 1, 8; mids = []
while lo <= hi:
    mid = (lo + hi) // 2; mids.append(mid)
    if a[mid] == 9: break
    elif a[mid] < 9: lo = mid + 1
    else: hi = mid - 1
assert mids == [4, 2, 3]
# 切り上げで計算した場合は 5, 3
lo, hi = 1, 8; up = []
while lo <= hi:
    mid = (lo + hi + 1) // 2; up.append(mid)
    if a[mid] == 9: break
    elif a[mid] < 9: lo = mid + 1
    else: hi = mid - 1
assert up == [5, 3]
# 大小を取り違えて逆側へ絞った場合は 4, 6, 7, 8 で見つからない
lo, hi = 1, 8; rev = []
while lo <= hi:
    mid = (lo + hi) // 2; rev.append(mid)
    if a[mid] == 9: break
    elif a[mid] > 9: lo = mid + 1
    else: hi = mid - 1
assert rev == [4, 6, 7, 8]
check('qd-al2-05', ', '.join(map(str, mids)))

# 06 単方向リストで3番目に現れる値
val = A(40, 10, 20, 30); nxt = A(0, 3, 4, 1); k = 2; seq = []
while k != 0: seq.append(val[k]); k = nxt[k]
assert seq == [10, 20, 30, 40]
assert val[3] == 20
check('qd-al2-06', seq[2])

# 07 バブルソートで i = 3 を終えた直後の配列（逆順の入力）
a = A(5, 4, 3, 2, 1); snap = {}
for i in range(1, 5):
    for j in range(1, 5 - i + 1):
        if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]
    snap[i] = a[1:]
assert snap[1] == [4, 3, 2, 1, 5] and snap[2] == [3, 2, 1, 4, 5] and snap[3] == [2, 1, 3, 4, 5] and snap[4] == [1, 2, 3, 4, 5]
ins = [3, 4, 5, 2, 1]   # 挿入ソートで先頭3要素を整列した形
assert sorted([5, 4, 3]) + [2, 1] == ins
check('qd-al2-07', '{' + ', '.join(map(str, snap[3])) + '}')

# 08 選択ソートの交換回数（逆順の入力）
a = A(5, 4, 3, 2, 1); cnt = 0; cmp = 0; sw = []
for i in range(1, 5):
    mm = i
    for j in range(i + 1, 6):
        cmp += 1
        if a[j] < a[mm]: mm = j
    if mm != i: a[i], a[mm] = a[mm], a[i]; cnt += 1; sw.append(i)
    if i == 2: assert a[1:] == [1, 2, 3, 4, 5]
assert cnt == 2 and sw == [1, 2] and cmp == 10 and a[1:] == [1, 2, 3, 4, 5]
check('qd-al2-08', cnt)

# 09 2ずつ減らす再帰の合計
calls = 0
def g(n):
    global calls; calls += 1
    if n <= 0: return 0
    return n + g(n - 2)
r = g(7)
assert r == 16 and calls == 5 and sum(range(1, 8)) == 28 and 7 + 5 + 3 == 15
check('qd-al2-09', r)

# 10 リングバッファの head
head = tail = 1; size = 0
def enq():
    global tail, size; size += 1; assert size <= 5; tail = tail % 5 + 1
def deq():
    global head, size; size -= 1; assert size >= 0; head = head % 5 + 1
for _ in range(3): enq()
for _ in range(2): deq()
for _ in range(4): enq()
for _ in range(3): deq()
assert head == 1 and tail == 3 and size == 2
check('qd-al2-10', head)
print('全問 OK')
