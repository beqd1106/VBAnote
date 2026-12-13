# -*- coding: utf-8 -*-
"""l-al4 の全40問の検算。
擬似言語を Python に書き写し、正解と「誤答がどんな間違いで出る値か」を実行して求める。
  python -I design/fe_new/out/_verify_l-al4.py          … JSON（l-al4.json）の選択肢・正解位置と照合
他のスクリプト（_build）は SIM を import して選択肢を作る。
"""
import json, math, os, sys
from collections import deque
sys.setrecursionlimit(300)
HERE = os.path.dirname(os.path.abspath(__file__))


def fmt(x):
    if isinstance(x, (list, tuple)):
        return ', '.join(fmt(v) for v in x)
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return ('%.2f' % x).rstrip('0').rstrip('.')
    return str(x)


def arr(x):
    return '{' + fmt(x) + '}'


class Boom(Exception):
    pass


# ---------- 再帰 ----------
def sq(n, base=0, step=lambda n: 2 * n - 1):
    return base if n == 0 else sq(n - 1, base, step) + step(n)


def rev_print(n, mode='ok'):
    out = []

    def f(n):
        if mode == 'gt10':
            cond = n > 10
        else:
            cond = n > 0
        if cond:
            if mode == 'after':
                f(n // 10)
                out.append(n % 10)
            elif mode == 'quot':
                out.append(n // 10)
                f(n // 10)
            else:
                out.append(n % 10)
                f(n // 10)
    f(n)
    return out


def sumcalls(n):
    calls = [0]

    def f(n):
        calls[0] += 1
        return 0 if n == 0 else n + f(n - 1)
    v = f(n)
    return calls[0], v


def hanoi(n, base=0, one_sided=False):
    if n == 0:
        return base
    if one_sided:
        return hanoi(n - 1, base, True) + 1
    return hanoi(n - 1, base) + 1 + hanoi(n - 1, base)


def maxsplit_calls(a):
    calls = [0]

    def g(lo, hi):
        calls[0] += 1
        if lo == hi:
            return a[lo - 1]
        mid = (lo + hi) // 2
        x = g(lo, mid)
        y = g(mid + 1, hi)
        return x if x > y else y
    v = g(1, len(a))
    return calls[0], v


A_BS = [2, 5, 8, 11, 14, 17, 20]


def bs_gen(a, key, fa, fb):
    """fa(mid) が lo の新しい値、fb(mid) が hi の新しい値。呼出し回数と結果を返す。"""
    stat = [0]

    def go(lo, hi):
        stat[0] += 1
        if stat[0] > 80:
            raise Boom
        if lo > hi:
            return 0
        mid = (lo + hi) // 2
        if a[mid - 1] == key:
            return mid
        if a[mid - 1] < key:
            return go(fa(mid), hi)
        return go(lo, fb(mid))
    try:
        r = go(1, len(a))
    except (Boom, RecursionError):
        return None, stat[0]
    return r, stat[0]


# ---------- 木 ----------
def walk(val, lc, rc, order, root=1):
    out = []

    def w(p):
        if p == 0:
            return
        if order == 'pre':
            out.append(val[p - 1])
        w(lc[p - 1])
        if order == 'in':
            out.append(val[p - 1])
        w(rc[p - 1])
        if order == 'post':
            out.append(val[p - 1])
    w(root)
    return out


def level(val, lc, rc):
    out = []
    q = deque([1])
    while q:
        p = q.popleft()
        out.append(val[p - 1])
        for c in (lc[p - 1], rc[p - 1]):
            if c:
                q.append(c)
    return out


def height(lc, rc, p=1):
    if p == 0:
        return 0
    l = height(lc, rc, lc[p - 1])
    r = height(lc, rc, rc[p - 1])
    return l + 1 if l > r else r + 1


def count_nodes(lc, rc, p=1):
    return 0 if p == 0 else 1 + count_nodes(lc, rc, lc[p - 1]) + count_nodes(lc, rc, rc[p - 1])


def count_leaves(lc, rc, p=1):
    if p == 0:
        return 0
    if lc[p - 1] == 0 and rc[p - 1] == 0:
        return 1
    return count_leaves(lc, rc, lc[p - 1]) + count_leaves(lc, rc, rc[p - 1])


def bst_search(val, lc, rc, key):
    p, c = 1, 0
    path = []
    while p != 0:
        c += 1
        path.append(p)
        if val[p - 1] == key:
            return c, path
        elif key < val[p - 1]:
            p = lc[p - 1]
        else:
            p = rc[p - 1]
    return c, path


# ---------- グラフ ----------
def dfs_order(m, start=1, post=False, reverse_j=False):
    n = len(m)
    seen = [False] * (n + 1)
    out = []

    def visit(p):
        seen[p] = True
        if not post:
            out.append(p)
        js = range(n, 0, -1) if reverse_j else range(1, n + 1)
        for j in js:
            if m[p - 1][j - 1] == 1 and not seen[j]:
                visit(j)
        if post:
            out.append(p)
    visit(start)
    return out


def bfs_order(m, start=1, use_stack=False):
    n = len(m)
    seen = [False] * (n + 1)
    seen[start] = True
    q = deque([start])
    out = []
    while q:
        p = q.pop() if use_stack else q.popleft()
        out.append(p)
        for j in range(1, n + 1):
            if m[p - 1][j - 1] == 1 and not seen[j]:
                seen[j] = True
                q.append(j)
    return out


def bfs_queue_after(m, k, mark_on_dequeue=False):
    """k 回目の取り出しと、その頂点の隣接頂点の処理を終えた直後のキュー"""
    n = len(m)
    seen = [False] * (n + 1)
    seen[1] = True
    q = deque([1])
    for _ in range(k):
        p = q.popleft()
        if mark_on_dequeue:
            seen[p] = True
        for j in range(1, n + 1):
            if m[p - 1][j - 1] == 1 and not seen[j]:
                if not mark_on_dequeue:
                    seen[j] = True
                q.append(j)
    return list(q)


def stack_dfs(m, k):
    """k 個目の頂点を出力し隣接頂点を積み終えた直後のスタック（底→頂）と出力順"""
    n = len(m)
    seen = [False] * (n + 1)
    st = [1]
    out = []
    snaps = []
    while st:
        p = st.pop()
        if not seen[p]:
            seen[p] = True
            out.append(p)
            for j in range(n, 0, -1):
                if m[p - 1][j - 1] == 1 and not seen[j]:
                    st.append(j)
            snaps.append(list(st))
        else:
            pass
    return snaps, out


def components(m):
    n = len(m)
    seen = [False] * (n + 1)

    def visit(p):
        seen[p] = True
        for j in range(1, n + 1):
            if m[p - 1][j - 1] == 1 and not seen[j]:
                visit(j)
    c = 0
    for p in range(1, n + 1):
        if not seen[p]:
            visit(p)
            c += 1
    return c


def bfs_dist(m, start=1):
    n = len(m)
    dist = [-1] * (n + 1)
    dist[start] = 0
    q = deque([start])
    while q:
        p = q.popleft()
        for j in range(1, n + 1):
            if m[p - 1][j - 1] == 1 and dist[j] == -1:
                dist[j] = dist[p] + 1
                q.append(j)
    return dist


def dfs_depth(m, start=1):
    n = len(m)
    dist = [-1] * (n + 1)
    dist[start] = 0

    def visit(p):
        for j in range(1, n + 1):
            if m[p - 1][j - 1] == 1 and dist[j] == -1:
                dist[j] = dist[p] + 1
                visit(j)
    visit(start)
    return dist


def mat(n, edges, directed=False):
    m = [[0] * n for _ in range(n)]
    for a, b in edges:
        m[a - 1][b - 1] = 1
        if not directed:
            m[b - 1][a - 1] = 1
    return m


# ---------- データ・誤り直し ----------
def total(a, end_off=0, start=1, shift=0):
    s = 0
    for i in range(start, len(a) + end_off + 1):
        k = i + shift
        if k < 1 or k > len(a):
            raise Boom
        s += a[k - 1]
    return s


def min_find(a, cmp='>', init='a1', start=2):
    m = a[0] if init == 'a1' else 0
    for i in range(start, len(a) + 1):
        x = a[i - 1]
        if (cmp == '>' and x > m) or (cmp == '<' and x < m):
            m = x
    return m


def bsearch_iter(a, key, cond='le', mid_ceil=False, lo_mode='plus', hi0=None):
    lo, hi = 1, (len(a) if hi0 is None else hi0)
    steps = 0
    while (lo <= hi if cond == 'le' else lo < hi):
        steps += 1
        if steps > 50:
            raise Boom
        mid = (lo + hi + 1) // 2 if mid_ceil else (lo + hi) // 2
        if mid < 1 or mid > len(a):
            raise Boom
        if a[mid - 1] == key:
            return mid
        elif a[mid - 1] < key:
            lo = mid + 1 if lo_mode == 'plus' else mid
        else:
            hi = mid - 1
    return 0


def movavg(a, end, off_hi=2, off_lo=0, div=3):
    m = []
    for i in range(1, end + 1):
        k1, k2, k3 = i + off_lo, i + 1 + off_lo, i + off_hi + off_lo
        # off_lo, off_hi は a[i+..] の添字のずらし
        idx = [i, i + 1, i + 2]
        if off_hi == -1:
            idx = [i, i + 1, i - 1]
        for k in idx:
            if k < 1 or k > len(a):
                raise Boom
        m.append(sum(a[k - 1] for k in idx) / div)
    return m


def maxpos(a, cmp='>=', init=1, start=2):
    pos = init
    for i in range(start, len(a) + 1):
        if pos < 1 or pos > len(a):
            raise Boom
        if (cmp == '>=' and a[i - 1] >= a[pos - 1]) or (cmp == '>' and a[i - 1] > a[pos - 1]):
            pos = i
    return pos


def maxpos_ok(a):
    best = max(a)
    return a.index(best) + 1


def hist(score, size, idx, inc):
    cnt = [0] * size
    for i in range(1, len(score) + 1):
        k = idx(score[i - 1], i)
        if k < 1 or k > size:
            raise Boom
        cnt[k - 1] += inc(score[i - 1])
    return cnt


def reverse_arr(a, jf, end):
    a = list(a)
    n = len(a)
    for i in range(1, end(n) + 1):
        j = jf(n, i)
        if j < 1 or j > n or i < 1 or i > n:
            raise Boom
        a[i - 1], a[j - 1] = a[j - 1], a[i - 1]
    return a


def variance_prog(a, mode='ok'):
    n = len(a)
    mean = sum(a) / n
    if mode == 'abs':
        v = sum(abs(x - mean) for x in a)
    else:
        v = sum((x - mean) * (x - mean) for x in a)
    if mode != 'nodiv':
        v = v / n
    if mode == 'sqrt':
        v = math.sqrt(v)
    return v


def t3(n, mode='ok'):
    out = []

    def t(n):
        if n > 0:
            if mode == 'pre':
                out.append(n)
            t(n - 1)
            if mode == 'ok':
                out.append(n)
            if mode == 'single':
                return
            t(n - 1)
            if mode == 'post':
                out.append(n)
    t(n)
    return out


def t3_single(n):
    out = []

    def t(n):
        if n > 0:
            t(n - 1)
            out.append(n)
    t(n)
    return out


def pw_calls(x, n, mode='ok'):
    calls = [0]

    def pw(n):
        calls[0] += 1
        if n == 0:
            return 1
        if n % 2 == 0 and mode == 'ok':
            h = pw(n // 2)
            return h * h
        return x * pw(n - 1)
    v = pw(n)
    return calls[0], v


def mode_val(data, size, cmp='>'):
    cnt = [0] * size
    for d in data:
        cnt[d - 1] += 1
    best, mode = 0, 0
    for v in range(1, size + 1):
        if (cmp == '>' and cnt[v - 1] > best) or (cmp == '>=' and cnt[v - 1] >= best):
            best, mode = cnt[v - 1], v
    return mode, best, cnt


def heap_pre(t, fl, fr):
    out = []
    cnt = [0]

    def w(p):
        cnt[0] += 1
        if cnt[0] > 200:
            raise Boom
        if p <= len(t):
            out.append(t[p - 1])
            w(fl(p))
            w(fr(p))
    try:
        w(1)
    except (Boom, RecursionError):
        return None
    return out


# ============ 各問の期待値 ============
SIM = {}   # id -> dict(correct=str, wrongs=[(label, str), ...])


def reg(qid, correct, wrongs):
    c = fmt(correct) if not isinstance(correct, str) else correct
    w = [(lab, fmt(v) if not isinstance(v, str) else v) for lab, v in wrongs]
    SIM[qid] = dict(correct=c, wrongs=w)
    vals = [x for _, x in w]
    assert c not in vals, (qid, 'wrong==correct', c, w)
    assert len(set(vals)) == len(vals), (qid, 'dup wrong', w)
    assert len(w) == 3, (qid, 'need 3 wrongs', w)


def build_sim():
    # ---- b01 sq ----
    reg('b-al4-01', sq(4), [('2nの差し引きを忘れた', sq(4, 0, lambda n: 2 * n)), ('基底を1にした', sq(4, 1)),
                           ('nを足すだけ', sq(4, 0, lambda n: n))])
    # ---- b02 rev ----
    reg('b-al4-02', rev_print(1359), [('出力を呼出しの後にした', rev_print(1359, 'after')), ('条件がn>10', rev_print(1359, 'gt10')),
                                      ('余りでなく商を出力', rev_print(1359, 'quot'))])
    # ---- b03 呼出し回数 ----
    c, v = sumcalls(4)
    reg('b-al4-03', c, [('基底の呼出しを数えない', c - 1), ('戻り値を答えた', v), ('1段で2回', 2 * 4)])
    # ---- b04 DFS ----
    G1 = mat(4, [(1, 2), (1, 3), (2, 4), (3, 4)])
    reg('b-al4-04', dfs_order(G1), [('幅優先', bfs_order(G1)), ('出力が最後(帰りがけ)', dfs_order(G1, post=True)),
                                    ('大きい番号から', dfs_order(G1, reverse_j=True))])
    # ---- b05 BFS ----
    G2 = mat(5, [(1, 3), (1, 4), (2, 3), (2, 5), (4, 5)])
    reg('b-al4-05', bfs_order(G2), [('深さ優先', dfs_order(G2)), ('番号順', [1, 2, 3, 4, 5]), ('スタックで取出し', bfs_order(G2, use_stack=True))])
    # ---- 木 ----
    VA, LA, RA = [7, 2, 9, 4, 5], [2, 4, 0, 0, 0], [3, 5, 0, 0, 0]
    reg('b-al4-06', walk(VA, LA, RA, 'pre'), [('中間順', walk(VA, LA, RA, 'in')), ('後行順', walk(VA, LA, RA, 'post')), ('段ごと', level(VA, LA, RA))])
    VB, LB, RB = [6, 3, 8, 5, 1], [2, 0, 5, 0, 0], [3, 4, 0, 0, 0]
    reg('b-al4-07', walk(VB, LB, RB, 'in'), [('先行順', walk(VB, LB, RB, 'pre')), ('後行順', walk(VB, LB, RB, 'post')), ('配列の並び', VB)])
    VC, LC, RC = [4, 9, 2, 7, 5, 3], [2, 4, 0, 0, 6, 0], [3, 0, 5, 0, 0, 0]
    reg('b-al4-13', walk(VC, LC, RC, 'post'), [('先行順', walk(VC, LC, RC, 'pre')), ('中間順', walk(VC, LC, RC, 'in')), ('配列の並び', VC)])
    # ---- b08 合計 ----
    a8 = [4, 7, 1, 8]
    assert total(a8) == 20
    SIM['b-al4-08fix'] = dict(
        ok=total(a8, 0),
        end_plus=lambda: total(a8, 1),
        start0=lambda: total(a8, 0, 0),
        shift=lambda: total(a8, -1, 1, 1))
    # ---- b14 最小値 ----
    a14 = [6, 3, 9, 2, 5]
    assert min_find(a14, '>') == 9 and min_find(a14, '<') == 2 and min_find(a14, '<', '0') == 0 and min_find(a14, '>', 'a1', 1) == 9
    # ---- b09 度数 ----
    sc = [3, 1, 3, 2, 3, 1]
    ok = hist(sc, 4, lambda s, i: s, lambda s: 1)
    reg('b-al4-09', arr(ok), [('1を代入', arr([min(x, 1) for x in ok])),
                              ('点数を足した', arr(hist(sc, 4, lambda s, i: s, lambda s: s))),
                              ('位置iを代入', None)] if False else [('1を代入', arr([min(x, 1) for x in ok])),
                                                              ('点数を足した', arr(hist(sc, 4, lambda s, i: s, lambda s: s))),
                                                              ('位置iを代入', arr(last_pos(sc, 4)))])
    # ---- b10 平均より大きい個数 ----
    a10 = [6, 9, 4, 5, 6]
    avg = sum(a10) / 5
    reg('b-al4-10', sum(1 for x in a10 if x > avg), [('以上で数えた', sum(1 for x in a10 if x >= avg)), ('小さい個数', sum(1 for x in a10 if x < avg)), ('平均そのもの', avg)])
    # ---- b15 移動平均 ----
    a15 = [3, 6, 9, 6, 12, 3]
    i = 3
    reg('b-al4-15', (a15[i - 1] + a15[i] + a15[i + 1]) / 3,
        [('前後に1つずつ', (a15[i - 2] + a15[i - 1] + a15[i]) / 3), ('手前2つ', (a15[i - 3] + a15[i - 2] + a15[i - 1]) / 3), ('割り忘れ', a15[i - 1] + a15[i] + a15[i + 1])])
    # ---- b11 halving ----
    def halv(cond):
        n, c = 64, 0
        while cond(n):
            n //= 2
            c += 1
        return c
    reg('b-al4-11', halv(lambda n: n > 1), [('n>=1', halv(lambda n: n >= 1)), ('商を答えた', 64 // 2), ('n-1回', 63)])
    # ---- b12 swap ----
    def swap_ok(last):
        a = [5, 2, 8]
        t = a[0]
        a[0] = a[2]
        last(a, t)
        return a
    SIM['b-al4-12'] = dict(
        ok=swap_ok(lambda a, t: a.__setitem__(2, t)),
        w1=swap_ok(lambda a, t: a.__setitem__(2, a[0])),
        w2=swap_ok(lambda a, t: None),   # t ← a[3] は a の中身を変えない
        w3=swap_ok(lambda a, t: a.__setitem__(0, t)))
    # ---- q01 hanoi ----
    reg('q-al4-01', hanoi(5), [('基底を1にした', hanoi(5, 1)), ('n=4の値', hanoi(4)), ('片側だけ呼ぶ', hanoi(5, 0, True))])
    # ---- q02 呼出し回数 ----
    a2 = [5, 9, 2, 7, 4, 8]
    c, v = maxsplit_calls(a2)
    reg('q-al4-02', c, [('要素数', len(a2)), ('分割の回数', c - len(a2)), ('2n', 2 * len(a2))])
    # ---- q03 bs 呼出し ----
    st = [0]
    r, calls = bs_gen(A_BS, 3, lambda m: m + 1, lambda m: m - 1)
    assert r == 0
    left_moves = 0
    lo, hi = 1, 7
    while lo <= hi:
        mid = (lo + hi) // 2
        if A_BS[mid - 1] == 3:
            break
        if A_BS[mid - 1] < 3:
            lo = mid + 1
        else:
            hi = mid - 1
            left_moves += 1
    reg('q-al4-03', calls, [('lo>hiの呼出しを数えない', calls - 1), ('全要素', 7), ('左へ進んだ回数', left_moves)])
    # ---- q04 高さ ----
    L4, R4 = [2, 4, 0, 0, 6, 0, 0], [3, 0, 0, 5, 7, 0, 0]
    reg('q-al4-04', height(L4, R4), [('辺の数', height(L4, R4) - 1), ('節点数', count_nodes(L4, R4)), ('葉の数', count_leaves(L4, R4))])
    # ---- q05 BST ----
    V5, L5, R5 = [40, 25, 60, 10, 30, 50, 70, 35], [2, 4, 6, 0, 0, 0, 0, 0], [3, 5, 7, 0, 8, 0, 0, 0]
    c, path = bst_search(V5, L5, R5, 35)
    assert path == [1, 2, 5, 8]
    sub_left = 1 + count_nodes(L5, R5, 2)
    reg('q-al4-05', c, [('見つけた節点を数えない', c - 1), ('配列の先頭から調べた', V5.index(35) + 1), ('左側すべて', sub_left)])
    # ---- q06 DFS 帰りがけ ----
    G6 = mat(6, [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (3, 6), (6, 5)], directed=True)
    ok6 = dfs_order(G6, post=True)
    reg('q-al4-06', ok6, [('行きがけ', dfs_order(G6)), ('幅優先', bfs_order(G6)), ('出た順の逆', list(reversed(ok6)))])
    # ---- q07 BFS キュー ----
    G7 = mat(6, [(1, 2), (1, 3), (2, 4), (2, 5), (3, 5), (4, 6), (5, 6)])
    reg('q-al4-07', bfs_queue_after(G7, 3), [('取出し前', bfs_queue_after(G7, 2)), ('1回多く取出し', bfs_queue_after(G7, 4)), ('取出し時にseen', bfs_queue_after(G7, 3, True))])
    # ---- q08 スタック DFS ----
    G8 = mat(6, [(1, 2), (1, 3), (2, 4), (3, 4), (3, 5), (5, 6)])
    snaps, out8 = stack_dfs(G8, 3)
    reg('q-al4-08', snaps[2], [('2回目直後', snaps[1]), ('重複を除いた', sorted(set(snaps[2]))[:1]), ('4回目直後', snaps[3])])
    # ---- q09 bsearch 誤り ----
    TESTS = [[3, 6, 9], [1], [2, 4], [1, 3, 5, 7, 9], [2, 4, 6, 8, 10, 12], [5, 6, 7, 8, 9, 10, 11]]

    def good(**kw):
        try:
            for a in TESTS:
                for key in list(a) + [0, 100, a[0] + 1]:
                    exp = a.index(key) + 1 if key in a else 0
                    if bsearch_iter(a, key, **kw) != exp:
                        return False
            return True
        except Boom:
            return False
    assert not good(cond='lt')
    SIM['q-al4-09'] = dict(ok=good(cond='le'), lo_mid=good(cond='lt', lo_mode='mid'), ceil=good(cond='lt', mid_ceil=True),
                           le_ceil=good(cond='le', mid_ceil=True), hi_plus=good(cond='lt', hi0=None), orig=good(cond='lt'))
    # ---- q10 移動平均 ----
    a10b = [3, 6, 9, 6, 12, 3]
    def ma_ok(end, third=lambda i: i + 2):
        try:
            res = []
            for i in range(1, end + 1):
                idx = [i, i + 1, third(i)]
                for k in idx:
                    if k < 1 or k > len(a10b):
                        raise Boom
                res.append(sum(a10b[k - 1] for k in idx) / 3)
            return res == [6, 7, 9, 7]
        except Boom:
            return False
    SIM['q-al4-10'] = dict(ok=ma_ok(4), end_minus1=ma_ok(5), third_prev=ma_ok(6, lambda i: i - 1), end_n=ma_ok(6))
    # ---- q11 最大の位置 ----
    TT = [[3, 9, 4, 9, 2], [5, 5, 5], [1, 2, 3], [9, 1, 9], [4]]
    def mp_good(cmp, init=1, start=2):
        try:
            return all(maxpos(a, cmp, init, start) == maxpos_ok(a) for a in TT)
        except Boom:
            return False
    SIM['q-al4-11'] = dict(orig=mp_good('>='), ok=mp_good('>'), init0=mp_good('>=', 0), start1=mp_good('>=', 1, 1), first=maxpos([3, 9, 4, 9, 2], '>='))
    # ---- q12 度数 ----
    sc12 = [0, 3, 1, 3, 5, 0, 3]
    ok12 = hist(sc12, 6, lambda s, i: s + 1, lambda s: 1)
    def tryhist(idx, inc):
        try:
            return hist(sc12, 6, idx, inc)
        except Boom:
            return 'error'
    SIM['q-al4-12'] = dict(ok=ok12, a0=tryhist(lambda s, i: s, lambda s: 1), bsc=tryhist(lambda s, i: s + 1, lambda s: s), ai=tryhist(lambda s, i: i, lambda s: 1))
    # ---- q13 逆順 ----
    a13 = [1, 2, 3, 4, 5, 6]
    def rv(jf, end):
        try:
            return reverse_arr(a13, jf, end)
        except Boom:
            return 'error'
    SIM['q-al4-13'] = dict(ok=rv(lambda n, i: n - i + 1, lambda n: n // 2), n_all=rv(lambda n, i: n - i + 1, lambda n: n),
                           minus=rv(lambda n, i: n - i, lambda n: n // 2), minus_all=rv(lambda n, i: n - i, lambda n: n))
    # ---- q14 分散 ----
    a14 = [2, 4, 4, 4, 5, 5, 7, 9]
    reg('q-al4-14', variance_prog(a14), [('割り忘れ', variance_prog(a14, 'nodiv')), ('平方根', variance_prog(a14, 'sqrt')), ('絶対値', variance_prog(a14, 'abs'))])
    # ---- q15 内積 ----
    A15, B15 = [2, 0, 3, 1, 4], [1, 5, 1, 3, 2]
    dot = sum(x * y for x, y in zip(A15, B15))
    reg('q-al4-15', dot, [('合計の積', sum(A15) * sum(B15)), ('差の絶対値の合計', sum(abs(x - y) for x, y in zip(A15, B15))), ('合計の和', sum(A15) + sum(B15))])
    # ---- d01 ----
    c01 = sum(1 for i in range(1, 8) for j in range(i + 1, 8))
    reg('d-al4-01', c01, [('j=iから', sum(1 for i in range(1, 8) for j in range(i, 8))), ('全組', 49), ('順序つき', sum(1 for i in range(1, 8) for j in range(1, 8) if i != j))])
    # ---- d02 ----
    c02 = sum(1 for i in range(1, 7) for j in range(1, 7) if i == j or i + j == 7)
    reg('d-al4-02', c02, [('片方だけ', sum(1 for i in range(1, 7) for j in range(1, 7) if i == j)), ('常に実行', 36), ('andと読む', sum(1 for i in range(1, 7) for j in range(1, 7) if i == j and i + j == 7))])
    # ---- d03 ----
    reg('d-al4-03', t3(3), [('先に出力', t3(3, 'pre')), ('最後に出力', t3(3, 'post')), ('呼出し1回', t3_single(3))])
    # ---- d04 ----
    c, v = pw_calls(3, 10)
    assert v == 3 ** 10
    reg('d-al4-04', c, [('基底を数えない', c - 1), ('nを1ずつ減らす', pw_calls(3, 10, 'slow')[0]), ('log切上げ', math.ceil(math.log2(10)))])
    # ---- d05 最大値の初期値 ----
    def mx0(a):
        m = 0
        for x in a:
            if x > m:
                m = x
        return m
    CH5 = [[-3, -7, -1], [4, 9, 2], [0, 5, 5], [6, 6, 6]]
    SIM['d-al4-05'] = dict(arrs=CH5, bad=[mx0(a) != max(a) for a in CH5])
    # ---- d06 再帰2分探索の空欄 ----
    def bs_good(fa, fb):
        for a in ([2, 5, 8, 11, 14, 17, 20], [1], [3, 6]):
            for key in list(a) + [0, 100, a[0] + 1]:
                exp = a.index(key) + 1 if key in a else 0
                r, _ = bs_gen(a, key, fa, fb)
                if r != exp:
                    return False
        return True
    SIM['d-al4-06'] = dict(ok=bs_good(lambda m: m + 1, lambda m: m - 1), same=bs_good(lambda m: m, lambda m: m),
                           swap=bs_good(lambda m: m - 1, lambda m: m + 1), half=bs_good(lambda m: m + 1, lambda m: m))
    # ---- d07 最頻値 ----
    d07 = [2, 5, 2, 3, 5, 2, 5, 1, 4]
    m1, b1, _ = mode_val(d07, 5, '>')
    m2, b2, _ = mode_val(d07, 5, '>=')
    reg('d-al4-07', m1, [('>= で更新', m2), ('件数を答えた', b1), ('データ数', len(d07))])
    # ---- d08 連結成分 ----
    G9 = mat(7, [(1, 2), (2, 3), (4, 5)])
    c = components(G9)
    reg('d-al4-08', c, [('孤立点を除く', c - 2), ('辺の数', 3), ('頂点数', 7)])
    # ---- d09 距離 ----
    G10 = mat(6, [(1, 2), (2, 3), (3, 4), (4, 5), (1, 6), (6, 5)])
    bd, dd = bfs_dist(G10), dfs_depth(G10)
    reg('d-al4-09', bd[5], [('深さ優先の経路', dd[5]), ('頂点数', bd[5] + 1), ('隣の6の値', bd[6])])
    # ---- d10 配列の木 ----
    T10 = [8, 4, 9, 2, 6, 7, 5]
    okp = heap_pre(T10, lambda p: 2 * p, lambda p: 2 * p + 1)
    SIM['d-al4-10'] = dict(ok=okp, swap=heap_pre(T10, lambda p: 2 * p + 1, lambda p: 2 * p),
                           plus=heap_pre(T10, lambda p: p + 1, lambda p: p + 2), loop=heap_pre(T10, lambda p: 2 * p - 1, lambda p: 2 * p))


def last_pos(sc, size):
    cnt = [0] * size
    for i in range(1, len(sc) + 1):
        cnt[sc[i - 1] - 1] = i
    return cnt


build_sim()

# ---------- 選択肢が「文」や「組合せ」の問題：各選択肢が本当に正しいかを実行で判定 ----------
def _try(f):
    try:
        return f()
    except (Boom, RecursionError):
        return None


def _custom():
    C = {}
    S = SIM
    a8 = [4, 7, 1, 8]
    C['b-al4-08'] = [('繰返しの終わりの値を 要素数(a) にする', _try(lambda: total(a8, 0)) == 20),
                     ('繰返しの始まりの値を 0 にする', _try(lambda: total(a8, 0, 0)) == 20),
                     ('足す要素を a[i + 1] に変える', _try(lambda: total(a8, -1, 1, 1)) == 20),
                     ('繰返しの終わりの値を 要素数(a) + 1 にする', _try(lambda: total(a8, 1)) == 20)]

    def minv_swapvar():
        a = [6, 3, 9, 2, 5]
        m = a[0]
        for i in range(2, 6):
            if a[i - 1] > m:
                a[i - 1] = m
        return m
    a14 = [6, 3, 9, 2, 5]
    C['b-al4-14'] = [('a[i] > minV を a[i] < minV に変える', min_find(a14, '<') == 2),
                     ('minV ← a[1] を minV ← 0 に変える', min_find(a14, '>', '0') == 2),
                     ('for の始まりを 2 から 1 に変える', min_find(a14, '>', 'a1', 1) == 2),
                     ('minV ← a[i] を a[i] ← minV に変える', minv_swapvar() == 2)]

    def good9(**kw):
        try:
            for a in [[3, 6, 9], [1], [2, 4], [1, 3, 5, 7, 9], [2, 4, 6, 8, 10, 12], [5, 6, 7, 8, 9, 10, 11]]:
                for key in list(a) + [0, 100, a[0] + 1]:
                    exp = a.index(key) + 1 if key in a else 0
                    if bsearch_iter(a, key, **kw) != exp:
                        return False
            return True
        except (Boom, IndexError):
            return False
    C['q-al4-09'] = [('while の条件を lo ≦ hi にする', good9(cond='le')),
                     ('lo ← mid + 1 を lo ← mid にする', good9(cond='lt', lo_mode='mid')),
                     ('mid の計算を切り上げにする', good9(cond='lt', mid_ceil=True)),
                     ('hi の初期値を 要素数(a) + 1 にする', good9(cond='lt', hi0=99))]
    a10 = [3, 6, 9, 6, 12, 3]

    def ma(end, third=lambda i: i + 2):
        try:
            res = []
            for i in range(1, end + 1):
                idx = [i, i + 1, third(i)]
                for k in idx:
                    if k < 1 or k > 6:
                        return False
                res.append(sum(a10[k - 1] for k in idx) / 3)
            return res == [6, 7, 9, 7]
        except Exception:
            return False
    C['q-al4-10'] = [('繰返しの終わりを 要素数(a) - 2 にする', ma(4)),
                     ('繰返しの終わりを 要素数(a) - 1 にする', ma(5)),
                     ('a[i + 2] を a[i - 1] に変える', ma(6, lambda i: i - 1)),
                     ('÷ 3 を ÷ 要素数(a) に変える', False if True else None)]
    # 最後の案は割る数を変えるだけで添字の範囲外は直らない（終わりが要素数(a)のまま）
    assert not ma(6)
    TT = [[3, 9, 4, 9, 2], [5, 5, 5], [1, 2, 3], [9, 1, 9], [4]]

    def mp_le(a):
        pos = 1
        for i in range(2, len(a) + 1):
            if a[i - 1] <= a[pos - 1]:
                pos = i
        return pos
    C['q-al4-11'] = [('a[i] ≧ a[pos] の ≧ を > に変える', all(maxpos(a, '>') == maxpos_ok(a) for a in TT)),
                     ('pos ← 1 を pos ← 0 に変える', _try(lambda: all(maxpos(a, '>=', 0) == maxpos_ok(a) for a in TT)) is True),
                     ('for の始まりを 2 から 1 に変える', all(maxpos(a, '>=', 1, 1) == maxpos_ok(a) for a in TT)),
                     ('a[i] ≧ a[pos] の ≧ を ≦ に変える', all(mp_le(a) == maxpos_ok(a) for a in TT))]
    ok12 = S['q-al4-12']['ok']
    C['q-al4-12'] = [('a: score[i] + 1、b: 1', S['q-al4-12']['ok'] == ok12),
                     ('a: score[i]、b: 1', S['q-al4-12']['a0'] == ok12),
                     ('a: score[i] + 1、b: score[i]', S['q-al4-12']['bsc'] == ok12),
                     ('a: i、b: 1', S['q-al4-12']['ai'] == ok12)]
    want13 = [6, 5, 4, 3, 2, 1]
    C['q-al4-13'] = [('a: n - i + 1、b: n ÷ 2 の商', S['q-al4-13']['ok'] == want13),
                     ('a: n - i + 1、b: n', S['q-al4-13']['n_all'] == want13),
                     ('a: n - i、b: n ÷ 2 の商', S['q-al4-13']['minus'] == want13),
                     ('a: n - i、b: n', S['q-al4-13']['minus_all'] == want13)]
    s12 = S['b-al4-12']
    C['b-al4-12'] = [('a[3] ← t', s12['ok'] == [8, 2, 5]), ('a[3] ← a[1]', s12['w1'] == [8, 2, 5]),
                     ('t ← a[3]', s12['w2'] == [8, 2, 5]), ('a[1] ← t', s12['w3'] == [8, 2, 5])]
    C['d-al4-05'] = [('{-3, -7, -1}', S['d-al4-05']['bad'][0]), ('{4, 9, 2}', S['d-al4-05']['bad'][1]),
                     ('{0, 5, 5}', S['d-al4-05']['bad'][2]), ('{6, 6, 6}', S['d-al4-05']['bad'][3])]
    d6 = S['d-al4-06']
    C['d-al4-06'] = [('a: mid + 1、b: mid - 1', d6['ok']), ('a: mid、b: mid', d6['same']),
                     ('a: mid - 1、b: mid + 1', d6['swap']), ('a: mid + 1、b: mid', d6['half'])]
    d10 = S['d-al4-10']
    okp = d10['ok']
    C['d-al4-10'] = [('a: 2 × p、b: 2 × p + 1', d10['ok'] == okp), ('a: 2 × p + 1、b: 2 × p', d10['swap'] == okp),
                     ('a: p + 1、b: p + 2', d10['plus'] == okp), ('a: 2 × p - 1、b: 2 × p', d10['loop'] == okp)]
    for k, v in C.items():
        assert [t for _, t in v] == [True, False, False, False], (k, v)
    return C


CUSTOM = _custom()


def main():
    p = os.path.join(HERE, 'l-al4.json')
    d = json.load(open(p, encoding='utf-8'))
    qs = {q['id']: q for q in d['questions']}
    n_ok = 0
    for qid, q in qs.items():
        ch, ca = q['choices'], q['correctAnswers'][0]
        if qid in SIM and 'correct' in SIM[qid]:
            sim = SIM[qid]
            assert ch[ca] == sim['correct'], (qid, ch[ca], sim['correct'])
            wr = [c for i, c in enumerate(ch) if i != ca]
            assert sorted(wr) == sorted(x for _, x in sim['wrongs']), (qid, wr, sim['wrongs'])
        elif qid in CUSTOM:
            truth = dict(CUSTOM[qid])
            assert sorted(ch) == sorted(truth), (qid, ch)
            assert truth[ch[ca]] is True and sum(truth.values()) == 1, qid
        else:
            raise AssertionError('検算の対象が無い問題: ' + qid)
        n_ok += 1
    assert n_ok == 40, n_ok
    print('全%d問 一致：選択肢の正解と誤答がすべて実行結果と合っている' % n_ok)
    from collections import Counter
    print('正解位置', dict(sorted(Counter(q['correctAnswers'][0] for q in qs.values()).items())))


if __name__ == '__main__':
    if os.path.exists(os.path.join(HERE, 'l-al4.json')):
        main()
    else:
        print('SIM 構築OK（l-al4.json がまだ無いので照合は未実施）')
