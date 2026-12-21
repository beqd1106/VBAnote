# l-te6 追加ドリルの計算の確かめ（qd-te6-01・qd-te6-02）
from itertools import product

def cc(body, w, m=10):
    return sum(int(d) * x for d, x in zip(body, w)) % m

# qd-te6-01: 重みがすべて1（各桁をそのまま足して10で割った余り）の規則
W1 = (1, 1, 1, 1)
swap_missed = single_missed = cdigit_missed = both_plus1_missed = 0
for b in product(range(10), repeat=4):
    c = cc(b, W1)
    for i in range(3):  # 隣り合う2桁の入れ替え（異なる数字どうし）
        if b[i] != b[i + 1]:
            s = list(b); s[i], s[i + 1] = s[i + 1], s[i]
            if cc(s, W1) == c: swap_missed += 1
    for i in range(4):  # 1桁を別の数字に
        for v in range(10):
            if v != b[i]:
                s = list(b); s[i] = v
                if cc(s, W1) == c: single_missed += 1
    for v in range(10):  # 検査用の数字だけを打ち間違え
        if v != c and cc(b, W1) == v: cdigit_missed += 1
    for i in range(4):  # 2つの桁をどちらも1大きく
        for j in range(i + 1, 4):
            if b[i] < 9 and b[j] < 9:
                s = list(b); s[i] += 1; s[j] += 1
                if cc(s, W1) == c: both_plus1_missed += 1
assert swap_missed > 0 and single_missed == 0 and cdigit_missed == 0 and both_plus1_missed == 0
# 本文の重み 4,3,2,1 なら隣の入れ替えは見つかる例がある（本文の 31425→31245）
assert cc((3, 1, 2, 4), (4, 3, 2, 1)) == 3 and cc((3, 1, 4, 2), (4, 3, 2, 1)) == 5

# qd-te6-02: 重み 4,3,2,1・10で割った余り。正しいコード 2513+8、1桁目と2桁目を入れ替えて 52138 と入力
W = (4, 3, 2, 1)
assert sum(d * x for d, x in zip((2, 5, 1, 3), W)) == 28 and cc((2, 5, 1, 3), W) == 8
tot = sum(d * x for d, x in zip((5, 2, 1, 3), W))
assert tot == 31 and tot % 10 == 1 and tot // 10 == 3   # 再計算は1、商を使う誤りだと3
assert 1 != 8   # 末尾の8と一致しない→誤りと判定（どの桁かは特定しない）
print('qd-te6-01, qd-te6-02: all asserts passed')
