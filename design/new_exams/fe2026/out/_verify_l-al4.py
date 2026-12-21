# l-al4 追加ドリル qd-al4-01〜10 の答えを、擬似言語どおりに Python で動かして確かめる
from collections import deque

# 01 g(n): n=0 なら 1、それ以外は 3*g(n-1)-1。g(4)
def g(n): return 1 if n == 0 else 3 * g(n - 1) - 1
assert g(4) == 41
assert g(3) == 14                      # 1段少ない
def g_nominus(n): return 1 if n == 0 else 3 * g_nominus(n - 1)
assert g_nominus(4) == 81              # -1 を落とした
assert 3 ** 4 - 1 == 80                # 最後の段だけ -1

# 02 q(n): n>0 なら n出力 → q(n-1) → n出力
def q(n, out):
    if n > 0:
        out.append(n); q(n - 1, out); out.append(n)
    return out
assert q(3, []) == [3, 2, 1, 1, 2, 3]
def q_after(n, out):                   # 前の出力が無い場合
    if n > 0: q_after(n - 1, out); out.append(n)
    return out
assert q_after(3, []) == [1, 2, 3]

# 03 f(n): n≦1 なら n、それ以外 f(n-1)+f(n-2)。f(5) の呼出し回数
calls = {'all': 0, 'base': 0}
def f(n):
    calls['all'] += 1
    if n <= 1:
        calls['base'] += 1; return n
    return f(n - 1) + f(n - 2)
v = f(5)
assert v == 5 and calls['all'] == 15
assert calls['all'] - 1 == 14
assert calls['all'] - calls['base'] == 7

# 04 木：出力 1,4,3,9,8,5 になる本体の並び
val = [5, 3, 8, 1, 4, 9]; lc = [2, 4, 0, 0, 0, 0]; rc = [3, 5, 6, 0, 0, 0]
def walk(p, order, out):
    if p == 0: return out
    for step in order:
        if step == 'o': out.append(val[p - 1])
        elif step == 'l': walk(lc[p - 1], order, out)
        else: walk(rc[p - 1], order, out)
    return out
res = {o: walk(1, o, []) for o in ['olr', 'lor', 'lro', 'rlo']}
assert res['lro'] == [1, 4, 3, 9, 8, 5]           # 正解：左→右→出力
assert res['olr'] == [5, 3, 1, 4, 8, 9]
assert res['lor'] == [1, 3, 4, 5, 8, 9]
assert res['rlo'] == [9, 8, 4, 1, 3, 5]
assert sum(r == [1, 4, 3, 9, 8, 5] for r in res.values()) == 1

# 05 高さ
lc5 = [2, 0, 4, 6, 0, 0, 0]; rc5 = [3, 0, 5, 0, 0, 7, 0]
def h(p):
    if p == 0: return 0
    l = h(lc5[p - 1]); r = h(rc5[p - 1])
    return l + 1 if l > r else r + 1
assert h(1) == 5
leaves = sum(1 for i in range(7) if lc5[i] == 0 and rc5[i] == 0)
assert leaves == 3 and len(lc5) == 7 and h(1) - 1 == 4

# 06 二分探索木で 45 を探す（見つからない）
v6 = [50, 30, 70, 20, 40, 60, 80]; l6 = [2, 4, 6, 0, 0, 0, 0]; r6 = [3, 5, 7, 0, 0, 0, 0]
def search(key):
    p, c = 1, 0
    while p != 0:
        c += 1
        if v6[p - 1] == key: return c
        elif key < v6[p - 1]: p = l6[p - 1]
        else: p = r6[p - 1]
    return c
assert search(45) == 3

# 07 幅優先の出力順
E7 = [(1, 2), (1, 4), (2, 3), (2, 5), (4, 5), (3, 6), (5, 6)]
N7 = 6
m = [[0] * (N7 + 1) for _ in range(N7 + 1)]
for a, b in E7: m[a][b] = m[b][a] = 1
def bfs():
    seen = [False] * (N7 + 1); seen[1] = True; qu = deque([1]); out = []
    while qu:
        p = qu.popleft(); out.append(p)
        for j in range(1, N7 + 1):
            if m[p][j] == 1 and not seen[j]: seen[j] = True; qu.append(j)
    return out
def dfs():
    seen = [False] * (N7 + 1); out = []
    def visit(p):
        seen[p] = True; out.append(p)
        for j in range(1, N7 + 1):
            if m[p][j] == 1 and not seen[j]: visit(j)
    visit(1); return out
def lifo():                                    # 取り出しを後に入れた方にした版
    seen = [False] * (N7 + 1); seen[1] = True; st = [1]; out = []
    while st:
        p = st.pop(); out.append(p)
        for j in range(1, N7 + 1):
            if m[p][j] == 1 and not seen[j]: seen[j] = True; st.append(j)
    return out
assert bfs() == [1, 2, 4, 3, 5, 6]
assert dfs() == [1, 2, 3, 6, 5, 4]
assert lifo() == [1, 4, 5, 6, 3, 2]
# 08 降順の箇所を数える（a[i+1] を使う）
a8 = [5, 3, 8, 6, 2]
def cnt8(start, end, off=1, ge=False):
    c = 0
    for i in range(start, end + 1):
        j = i + off
        if i < 1 or j < 1 or i > len(a8) or j > len(a8): return 'range'
        x, y = a8[i - 1], a8[j - 1]
        if (x >= y) if ge else (x > y): c += 1
    return c
n = len(a8)
assert cnt8(1, n) == 'range'
assert cnt8(1, n - 1) == 3                    # 正解
assert cnt8(1, n - 2) == 2                    # 最後の組を調べない
assert cnt8(1, n, off=-1) == 'range'          # a[i-1] は i=1 で a[0]
assert cnt8(1, n, ge=True) == 'range'         # ≧ にしても a[6] を参照

# 09 最頻値（≧ で更新）
data = [4, 1, 4, 3, 1, 2, 1, 4]
cnt = [0] * 5
for x in data: cnt[x] += 1
best = mode = 0
for v in range(1, 5):
    if cnt[v] >= best: best, mode = cnt[v], v
assert (mode, best) == (4, 3)
best = mode = 0
for v in range(1, 5):
    if cnt[v] > best: best, mode = cnt[v], v
assert (mode, best) == (1, 3)
assert len(data) == 8

# 10 or の条件つき回数
c_or = sum(1 for i in range(1, 6) for j in range(1, 6) if i < j or i + j == 6)
c_and = sum(1 for i in range(1, 6) for j in range(1, 6) if i < j and i + j == 6)
c1 = sum(1 for i in range(1, 6) for j in range(1, 6) if i < j)
c2 = sum(1 for i in range(1, 6) for j in range(1, 6) if i + j == 6)
assert (c_or, c_and, c1, c2) == (13, 2, 10, 5)
assert c1 + c2 == 15

print('l-al4 verify: all OK')

# 07 の問題文に載せた隣接行列が辺の並びと一致するか
m_text = [[0, 1, 0, 1, 0, 0], [1, 0, 1, 0, 1, 0], [0, 1, 0, 0, 0, 1], [1, 0, 0, 0, 1, 0], [0, 1, 0, 1, 0, 1], [0, 0, 1, 0, 1, 0]]
assert all(m_text[i - 1][j - 1] == m[i][j] for i in range(1, 7) for j in range(1, 7))
# 05 の葉が 2, 5, 7 であること
assert [i + 1 for i in range(7) if lc5[i] == 0 and rc5[i] == 0] == [2, 5, 7]
print('l-al4 verify (matrix/leaves): OK')
