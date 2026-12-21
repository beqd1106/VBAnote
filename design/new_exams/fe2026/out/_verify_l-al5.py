# l-al5（科目B 擬似言語の演習）の全40問を Python で実行して照合する。
#   python -I _verify_l-al5.py
# 各問の擬似言語のプログラムを、配列の要素番号を1から数えるまま Python に写した。
#   ・値を問う問題 … 計算した値（選択肢と同じ書き方の文字列）が正解の選択肢と一致し、誤答のどれとも一致しないこと
#   ・穴埋め・直し方の問題 … 4つの選択肢を1つずつ入れて実行し、期待どおりに動くのが正解の選択肢だけであること
#   ・適切でない記述を選ぶ問題 … 4つの記述の真偽を実行で確かめ、偽になるのが正解の選択肢だけであること
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))


class Arr:
    """要素番号が1から始まる配列。0 や要素数を超える番号を使うと例外にする（範囲外の参照を見つけるため）。"""
    def __init__(self, *v): self.v = list(v)
    def _chk(self, i):
        if not (1 <= i <= len(self.v)): raise IndexError(f'範囲外の参照 [{i}]')
    def __getitem__(self, i): self._chk(i); return self.v[i - 1]
    def __setitem__(self, i, x): self._chk(i); self.v[i - 1] = x
    def __len__(self): return len(self.v)


def J(xs): return '、'.join(str(x) for x in xs)   # 出力の並び
def A(xs): return ', '.join(str(x) for x in xs)   # 配列の中身

VAL = {}    # qid -> 関数（選択肢と同じ書き方の答えを返す）
FILL = {}   # qid -> 関数(選択肢番号) -> その選択肢で期待どおり動くか
NEG = {}    # qid -> 関数() -> 4つの記述の真偽のリスト
def val(q):
    def d(f): VAL[q] = f; return f
    return d
def fill(q):
    def d(f): FILL[q] = f; return f
    return d
def neg(q):
    def d(f): NEG[q] = f; return f
    return d

# ---------------- 基礎 ----------------
@val('b-al5-01')
def _():
    n, c = 6, 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        c += 1
    return str(c)

B02 = {'p ← 0 を p ← 1 に変える': (1, 1, 3, 'mul'), 'p ← p × a[i] を p ← p + a[i] に変える': (0, 1, 3, 'add'),
       'for の範囲を「i を 0 から 3 まで」に変える': (0, 0, 3, 'mul'), 'for の範囲を「i を 1 から 2 まで」に変える': (0, 1, 2, 'mul')}
@fill('b-al5-02')
def _(choice):
    p0, lo, hi, op = B02[choice]
    a = Arr(2, 3, 4); p = p0
    try:
        for i in range(lo, hi + 1):
            p = p * a[i] if op == 'mul' else p + a[i]
    except IndexError:
        return False
    return p == 2 * 3 * 4

@val('b-al5-03')
def _():
    a = Arr(2, 7, 4); x = 0
    for i in range(3, 0, -1): x = x * 10 + a[i]
    return str(x)

@val('b-al5-04')
def _():
    i, c = 1, 0
    while i < 100:
        i *= 3; c += 1
    return str(c)

@val('b-al5-05')
def _():
    def findLast(a, key):
        for i in range(len(a), 0, -1):
            if a[i] == key: return i
        return 0
    return str(findLast(Arr(3, 8, 3, 5, 3, 9), 3))

@val('b-al5-06')
def _():
    a = Arr(1, 2, 4, 3, 5); p = 0; sw = True
    while sw:
        sw = False; p += 1
        for i in range(1, 5):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]; sw = True
    return str(p)

@val('b-al5-07')
def _():
    a = Arr(2, 2, 3, 5, 5, 5, 8); k = 1
    for i in range(2, 8):
        if a[i] != a[k]:
            k += 1; a[k] = a[i]
    return str(k)

def rpn(tokens, op):
    st = []
    for t in tokens:
        if t in ('+', '×', '-'):
            x = st.pop(); y = st.pop(); st.append(op(t, x, y))
        else:
            st.append(int(t))
    return st.pop()

@val('b-al5-08')
def _():
    return str(rpn(['3', '4', '+', '2', '×'], lambda t, x, y: y + x if t == '+' else y * x))

@val('b-al5-09')
def _():
    from collections import deque
    t = Arr(3, 1, 4); q = deque([1, 2, 3]); out = []
    while q:
        p = q.popleft()
        if t[p] > 2:
            t[p] -= 2; q.append(p)
        else:
            out.append(p)
    return J(out)

@val('b-al5-10')
def _():
    out = []
    def bin_(n):
        if n >= 2: bin_(n // 2)
        out.append(n % 2)
    bin_(11)
    return J(out)

@val('b-al5-11')
def _():
    s = 'AABBBCAA'; c = 1
    for i in range(2, len(s) + 1):
        if s[i - 1] != s[i - 2]: c += 1
    return str(c)

@val('b-al5-12')
def _():
    x, c = 13, 0
    while x != 0:
        c += x & 1; x >>= 1
    return str(c)

@val('b-al5-13')
def _():
    x = 7
    return str((x << 3) + (x << 1))

@val('b-al5-14')
def _():
    n, p, out = 60, 2, []
    while n > 1:
        if n % p == 0:
            out.append(p); n //= p
        else:
            p += 1
    return J(out)

def hash_insert(keys, size=7):
    tbl = Arr(*([0] * size)); pos = {}
    for k in keys:
        h = k % size + 1
        while tbl[h] != 0: h = h % size + 1
        tbl[h] = k; pos[k] = h
    return tbl, pos

@val('b-al5-15')
def _():
    return str(hash_insert([10, 17, 5, 24])[1][24])

# ---------------- 確認 ----------------
@val('q-al5-01')
def _():
    c = 0
    for i in range(1, 6):
        for j in range(1, i + 1):
            if (i * j) % 3 == 0: c += 1
    return str(c)

@val('q-al5-02')
def _():
    a = Arr(4, 9, 15, 22, 31, 40, 47, 58); key = 35; lo, hi = 1, 8
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] < key: lo = mid + 1
        else: hi = mid - 1
    return str(lo)

def merge(cond):
    a = Arr(2, 5, 9); b = Arr(3, 4, 10); c = Arr(0, 0, 0, 0, 0, 0); i = j = k = 1
    while i <= 3 and j <= 3:
        if cond(a, b, i, j):
            c[k] = a[i]; i += 1
        else:
            c[k] = b[j]; j += 1
        k += 1
    while i <= 3:
        c[k] = a[i]; i += 1; k += 1
    while j <= 3:
        c[k] = b[j]; j += 1; k += 1
    return c.v
# 問題文では配列名を x、y、z としている（ここの a、b、c がそれに当たる）
Q03F = {'x[i] ≦ y[j]': lambda a, b, i, j: a[i] <= b[j], 'x[i] ≧ y[j]': lambda a, b, i, j: a[i] >= b[j],
        'i ≦ j': lambda a, b, i, j: i <= j, 'x[i] ≦ y[i]': lambda a, b, i, j: a[i] <= b[i]}
@fill('q-al5-03')
def _(choice):
    return merge(Q03F[choice]) == [2, 3, 4, 5, 9, 10]

Q04F = {'y - x': lambda x, y: y - x, 'x - y': lambda x, y: x - y, 'x + y': lambda x, y: x + y, 'y': lambda x, y: y}
@fill('q-al5-04')
def _(choice):
    f = Q04F[choice]
    ok1 = rpn(['9', '5', '2', '-', '-'], lambda t, x, y: f(x, y)) == 9 - (5 - 2)
    ok2 = rpn(['8', '3', '-'], lambda t, x, y: f(x, y)) == 8 - 3
    return ok1 and ok2

def bracket(s):
    st = []
    for i in range(1, len(s) + 1):
        c = s[i - 1]
        if c in '([':
            st.append(c)
        else:
            if not st: return i
            t = st.pop()
            if (c == ')' and t != '(') or (c == ']' and t != '['): return i
    if st: return len(s) + 1
    return 0

@val('q-al5-05')
def _():
    return str(bracket('([]([)])'))

@val('q-al5-06')
def _():
    cnt = [0]
    def comb(n, k):
        cnt[0] += 1
        if k == 0 or k == n: return 1
        return comb(n - 1, k - 1) + comb(n - 1, k)
    comb(4, 2)
    return str(cnt[0])

def find(s, t):
    cmp = 0
    for i in range(1, len(s) - len(t) + 2):
        ok = True; j = 1
        while ok and j <= len(t):
            cmp += 1
            if s[i + j - 2] != t[j - 1]: ok = False
            else: j += 1
        if ok: return i, cmp
    return 0, cmp

@val('q-al5-07')
def _():
    return str(find('ABABCABC', 'ABC')[0])

@val('q-al5-08')
def _():
    x, seq = 44, []
    while x != 0:
        x = x & (x - 1); seq.append(x)
    return J(seq)

@val('q-al5-09')
def _():
    f = 9
    f = f | 4
    f = f & 14
    if (f & 8) != 0: f = f | 2
    return str(f)

@val('q-al5-10')
def _():
    s = '10110'; v = 0
    for ch in s:
        v = v * 2
        if ch == '1': v += 1
    return str(v)

Q11 = {'for の範囲を「i を 2 から 5 まで」に変える': (2, 5, 'and'),
       'for の範囲を「i を 1 から 5 まで」に変える': (1, 5, 'and'),
       'for の範囲を「i を 2 から 6 まで」に変える': (2, 6, 'and'),
       'if の条件の and を or に変える': (1, 6, 'or')}
@fill('q-al5-11')
def _(choice):
    lo, hi, op = Q11[choice]
    # 擬似言語の and・or を「両辺とも求める」場合と「左辺で決まれば右辺を求めない」場合の両方で試し、
    # どちらでも範囲外の参照が起きず c が 2 になるものだけを正しい直し方とする
    results = []
    for short in (False, True):
        a = Arr(3, 7, 4, 6, 2, 8); c = 0
        try:
            for i in range(lo, hi + 1):
                l = a[i] > a[i - 1]
                if short and op == 'and' and not l: continue
                if short and op == 'or' and l: c += 1; continue
                r = a[i] > a[i + 1]
                if (l and r) if op == 'and' else (l or r): c += 1
            results.append(c == 2)
        except IndexError:
            results.append(False)
    return all(results)

# 問題文では元の配列名を d としている
Q12 = {'s[2]': ('s', 2), 's[3]': ('s', 3), 'd[2]': ('a', 2), 's[1]': ('s', 1)}
@fill('q-al5-12')
def _(choice):
    a = Arr(4, 1, 6, 3, 5); s = Arr(0, 0, 0, 0, 0); s[1] = a[1]
    for i in range(2, 6): s[i] = s[i - 1] + a[i]
    arr, k = Q12[choice]
    r = s[5] - (s if arr == 's' else a)[k]
    return r == a[3] + a[4] + a[5]

@val('q-al5-13')
def _():
    h = Arr(9, 7, 8, 3, 5, 0); n = 5
    n += 1; h[n] = 10; i = n; cont = True
    while i > 1 and cont:
        p = i // 2
        if h[p] < h[i]:
            h[p], h[i] = h[i], h[p]; i = p
        else:
            cont = False
    return A(h.v)

@val('q-al5-14')
def _():
    a = Arr(1, 3, 4, 7, 9); b = Arr(2, 3, 7, 8, 9, 10); i = j = 1; c = it = 0
    while i <= 5 and j <= 6:
        it += 1
        if a[i] == b[j]:
            c += 1; i += 1; j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return str(it)

@val('q-al5-15')
def _():
    a, b = 6, 10; l = a; c = 0
    while l % b != 0:
        l += a; c += 1
    return str(c)

# ---------------- ドリル ----------------
@val('d-al5-01')
def _():
    a = Arr(3, 1, 2, 5, 4); last = 5; sw = True; cmp = 0
    while sw:
        sw = False
        for i in range(1, last):
            cmp += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]; sw = True
        last -= 1
    return str(cmp)

@val('d-al5-02')
def _():
    a = Arr(5, 8, 2, 9, 1, 6); p = a[1]; k = 1
    for i in range(2, 7):
        if a[i] < p:
            k += 1; a[k], a[i] = a[i], a[k]
    a[1], a[k] = a[k], a[1]
    return A(a.v)

@val('d-al5-03')
def _():
    p = Arr(*([True] * 20)); c = 0
    for i in range(2, 5):
        if p[i]:
            j = i * i
            while j <= 20:
                p[j] = False; c += 1; j += i
    return str(c)

@val('d-al5-04')
def _():
    return str(find('AABAAAB', 'AAAB')[1])

@val('d-al5-05')
def _():
    s = 'AAABCC'; out = []; c = 1
    for i in range(2, len(s) + 1):
        if s[i - 1] == s[i - 2]:
            c += 1
        else:
            out += [s[i - 2], c]; c = 1
    out += [s[-1], c]
    return J(out)

@val('d-al5-06')
def _():
    a = Arr(2, -5, 3, 4, -1, 2, -6, 1); cur = best = a[1]
    for i in range(2, 9):
        cur = cur + a[i] if cur + a[i] > a[i] else a[i]
        if cur > best: best = cur
    return str(best)

@val('d-al5-07')
def _():
    a = Arr(1, 2, 4, 5, 7, 8, 11); i, j = 1, 7; c = it = 0
    while i < j:
        it += 1
        if a[i] + a[j] == 9:
            c += 1; i += 1; j -= 1
        elif a[i] + a[j] < 9:
            i += 1
        else:
            j -= 1
    return str(it)

@val('d-al5-08')
def _():
    def f(n):
        if n <= 1: return 1
        return f(n - 1) + 2 * f(n - 2)
    return str(f(5))

def maxpos(ge):
    a = Arr(4, 9, 2, 9, 6); m = 1; c = 0; judge = 0
    for i in range(2, 6):
        judge += 1
        if (a[i] >= a[m]) if ge else (a[i] > a[m]):
            m = i; c += 1
    return m, c, judge
@neg('d-al5-09')
def _():
    m, c, judge = maxpos(True)
    m2, _, _ = maxpos(False)
    return {'終了時の m の値は 4 である': m == 4,
            'm ← i が実行される回数は 2 回である': c == 2,
            '条件を a[i] > a[m] に変えると、終了時の m の値は 2 になる': m2 == 2,
            'if の条件の判定が行われる回数は 5 回である': judge == 5}

@val('d-al5-10')
def _():
    a = [[1, 2, 3], [4, 5, 6]]; b = [[0, 0] for _ in range(3)]
    for i in range(1, 3):
        for j in range(1, 4):
            b[j - 1][3 - i - 1] = a[i - 1][j - 1]
    return '{' + ', '.join('{' + ', '.join(map(str, r)) + '}' for r in b) + '}'


def main():
    p = os.path.join(HERE, 'l-al5.json')
    if not os.path.exists(p):
        for k, f in VAL.items(): print(k, f())
        for k, f in NEG.items(): print(k, f())
        return 1
    Q = {q['id']: q for q in json.load(open(p, encoding='utf-8'))['questions']}
    ng = 0
    for qid, q in Q.items():
        ch, ca = q['choices'], q['correctAnswers'][0]
        if qid in VAL:
            got = VAL[qid]()
            ok = got == ch[ca] and all(got != c for i, c in enumerate(ch) if i != ca)
            print(f'{qid} {"OK" if ok else "NG"}  実行結果={got}  正解の選択肢={ch[ca]}')
        elif qid in FILL:
            res = [FILL[qid](c) for c in ch]
            ok = res[ca] and sum(res) == 1
            print(f'{qid} {"OK" if ok else "NG"}  選択肢ごとに入れて実行={res}  正解={ca}')
        elif qid in NEG:
            tv = NEG[qid]()
            res = [tv[c] for c in ch]
            ok = (not res[ca]) and sum(res) == 3
            print(f'{qid} {"OK" if ok else "NG"}  各記述の真偽={res}  適切でないもの={ca}')
        else:
            ok = False; print(f'{qid} NG  照合コードが無い')
        ng += not ok
    missing = set(VAL) | set(FILL) | set(NEG)
    missing -= set(Q)
    for m in sorted(missing): print(m, 'NG  JSON に無い'); ng += 1
    print('ALL OK' if ng == 0 and len(Q) == 40 else f'NG {ng}件')
    return 0 if ng == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
