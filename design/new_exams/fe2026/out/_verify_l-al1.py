# l-al1（擬似言語の読み方とトレース）追加ドリル qd-al1-01〜10 の答えを Python で実行して確かめる。
#   python -I _verify_l-al1.py
# 擬似言語のプログラムを、配列の添字を1から数えるまま Python に写した。
# drill_out/l-al1.json があれば、計算した答えが正解の選択肢と一致し、誤答のどれとも一致しないことも確かめる。
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))


class Arr:
    """添字が1から始まる配列。範囲外の参照は例外にする。"""
    def __init__(self, *v): self.v = list(v)
    def _chk(self, i):
        if not (1 <= i <= len(self.v)): raise IndexError(f'範囲外の参照 [{i}]')
    def __getitem__(self, i): self._chk(i); return self.v[i - 1]
    def __setitem__(self, i, x): self._chk(i); self.v[i - 1] = x
    def __len__(self): return len(self.v)


ANS = {}


# 01 while と do … while（条件が最初から偽）
def p01():
    # A: while
    i, s = 5, 0
    while i < 3:
        s += i; i += 1
    a = s
    # B: do … while
    i, s = 5, 0
    while True:
        s += i; i += 1
        if not (i < 3): break
    b = s
    return f'A は {a}、B は {b}'
ANS['qd-al1-01'] = p01()


# 02 一時変数なしの「入替え」
def p02():
    x, y = 3, 8
    x = y
    y = x
    return f'x は {x}、y は {y}'
ANS['qd-al1-02'] = p02()


# 03 最大値の位置（> なので同じ値なら先の位置のまま）
def p03():
    a = Arr(4, 9, 2, 9, 7)
    m = 1
    for i in range(2, len(a) + 1):
        if a[i] > a[m]: m = i
    return str(m)
ANS['qd-al1-03'] = p03()
# 誤答の確認：≧ にすると後ろの 9 の位置になる
_a = Arr(4, 9, 2, 9, 7); _m = 1
for _i in range(2, 6):
    if _a[_i] >= _a[_m]: _m = _i
assert _m == 4


# 04 elseif は最初に真になった1か所だけ
def p04():
    c3 = c5 = 0
    for i in range(1, 16):
        if i % 3 == 0: c3 += 1
        elif i % 5 == 0: c5 += 1
    assert c3 == 5
    return str(c5)
ANS['qd-al1-04'] = p04()


# 05 return で関数が終わる
def g(n):
    if n % 3 == 0:
        return n // 3
    n = n + 1
    return n * 2
def p05():
    assert g(9) == 3 and g(4) == 10
    return str(g(9) + g(4))
ANS['qd-al1-05'] = p05()
# 誤答の確認：return 後も続けた場合 g(9)=20 → 30、g(4) で n ← n + 1 を飛ばすと 8 → 11
assert (9 + 1) * 2 + 10 == 30 and 3 + 4 * 2 == 11


# 06 not と and の式が true になる値
def e06(x): return (not (x % 3 == 0)) and x > 4
def p06():
    ok = [x for x in (7, 6, 4, 3) if e06(x)]
    assert ok == [7], ok
    return '7'
ANS['qd-al1-06'] = p06()


# 07 桁を逆順に並べる（途中の 0 も残る）
def p07():
    n, r = 305, 0
    while n > 0:
        r = r * 10 + n % 10
        n = (n - n % 10) // 10
    return str(r)
ANS['qd-al1-07'] = p07()


# 08 do … while で 3 倍を繰り返した回数
def p08():
    x, c = 1, 0
    hist = []
    while True:
        x = x * 3; c += 1; hist.append(x)
        if not (x < 100): break
    assert hist == [3, 9, 27, 81, 243]
    return str(c)
ANS['qd-al1-08'] = p08()


# 09 適切でない記述（記述の真偽を実行で確かめる）
def p09():
    # return の後ろの行は実行されない
    trace = []
    def f():
        trace.append('前'); return 1
        trace.append('後')  # noqa: 到達しない
    f(); ret_runs_after = ('後' in trace)
    # elseif：真になった後ろの条件は調べない
    checked = []
    def cond(k, v): checked.append(k); return v
    if cond(1, False): pass
    elif cond(2, True): pass
    elif cond(3, True): pass
    later_not_checked = (checked == [1, 2])
    # for は終わりの値の周も実行する
    n = 4; seen = [i for i in range(1, n + 1)]
    last_included = (seen[-1] == n)
    # 要素数 = 最後の添字
    d = Arr(6, 1, 8); count_is_last = True
    try: d[len(d)]
    except IndexError: count_is_last = False
    truth = {
        'return を実行した関数は、後ろに書いた行も実行してから呼出し元へ戻る': ret_runs_after,
        'if … elseif では、真になった条件より後ろにある条件は調べられない': later_not_checked,
        'for で i を 1 から n まで増やすとき、i が n の周も本体を実行する': last_included,
        '要素数(data) の値は、配列 data の最後の要素の添字と同じになる': count_is_last,
    }
    false_ones = [k for k, v in truth.items() if not v]
    assert len(false_ones) == 1, truth
    return false_ones[0]
ANS['qd-al1-09'] = p09()


# 10 無限ループになるもの（上限回数で打ち切って判定）
def runs_forever(i, cond, step, limit=10000):
    k = 0
    while cond(i):
        i = step(i); k += 1
        if k > limit: return True
    return False
def p10():
    progs = {
        'i ← 5 から、while (i > 0) で i ← i - 1 を繰り返す': (5, lambda i: i > 0, lambda i: i - 1),
        'i ← 5 から、while (i < 10) で i ← i + 2 を繰り返す': (5, lambda i: i < 10, lambda i: i + 2),
        'i ← 5 から、while (i < 10) で i ← i - 1 を繰り返す': (5, lambda i: i < 10, lambda i: i - 1),
        'i ← 5 から、while (i > 10) で i ← i + 1 を繰り返す': (5, lambda i: i > 10, lambda i: i + 1),
    }
    inf = [k for k, (i, c, s) in progs.items() if runs_forever(i, c, s)]
    assert len(inf) == 1, inf
    return inf[0]
ANS['qd-al1-10'] = p10()


EXPECT = {'qd-al1-01': 'A は 0、B は 5', 'qd-al1-02': 'x は 8、y は 8', 'qd-al1-03': '2', 'qd-al1-04': '2',
          'qd-al1-05': '13', 'qd-al1-06': '7', 'qd-al1-07': '503', 'qd-al1-08': '5'}
for k, v in EXPECT.items():
    assert ANS[k] == v, (k, ANS[k], v)

# drill_out の JSON と照合
p = os.path.join(HERE, '..', 'drill_out', 'l-al1.json')
if os.path.exists(p):
    Q = {q['id']: q for q in json.load(open(p, encoding='utf-8'))['questions']}
    for qid, a in ANS.items():
        if qid not in Q: print(qid, 'JSONにまだ無い'); continue
        q = Q[qid]; ch = q['choices']; ca = q['correctAnswers'][0]
        assert ch[ca] == a, (qid, '正解の選択肢', ch[ca], '計算', a)
        assert ch.count(a) == 1, (qid, '計算した答えが誤答にもある')
    print('JSON と照合 OK')
for k in sorted(ANS): print(k, ANS[k])
print('ALL OK')
