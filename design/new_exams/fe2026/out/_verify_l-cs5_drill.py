# l-cs5 追加ドリルの計算問題の答えを確かめる
from collections import deque

def rr(tasks, q):
    """tasks: [(name, burst)] すべて時刻0到着・この順。完了時刻を返す"""
    dq = deque([[n, b] for n, b in tasks]); t = 0; done = {}
    while dq:
        n, r = dq.popleft(); run = min(q, r); t += run; r -= run
        if r: dq.append([n, r])
        else: done[n] = t
    return done

def prio(tasks, preemptive):
    """tasks: name -> (arrival, burst, priority 大きいほど高い)。1ms刻みで完了時刻を返す"""
    rem = {n: b for n, (a, b, p) in tasks.items()}; t = 0; done = {}; cur = None
    while len(done) < len(tasks):
        ready = [n for n, (a, b, p) in tasks.items() if a <= t and n not in done]
        if cur is None or preemptive:
            cur = max(ready, key=lambda n: tasks[n][2]) if ready else None
        if cur is None: t += 1; continue
        rem[cur] -= 1; t += 1
        if rem[cur] == 0: done[cur] = t; cur = None
    return done

# qd-cs5-01 ラウンドロビン q=2, A4 B2 C3 の平均ターンアラウンドタイム
d = rr([('A', 4), ('B', 2), ('C', 3)], 2)
assert d == {'B': 4, 'A': 8, 'C': 9}, d
assert sum(d.values()) / 3 == 7
# 選択肢 3(処理時間の平均) 7(正解) 8(Aの完了) 9(最後の完了)
assert (4 + 2 + 3) / 3 == 3

# qd-cs5-02 優先度 プリエンプティブ X(低,0,3) Y(高,2,2) Z(中,3,3) の X の待ち時間
T = {'X': (0, 3, 1), 'Y': (2, 2, 3), 'Z': (3, 3, 2)}
dp = prio(T, True)
assert dp == {'Y': 4, 'Z': 7, 'X': 8}, dp
assert dp['X'] - 0 - 3 == 5          # 正解 5
assert dp['Z'] == 7 and dp['X'] == 8  # 誤答 7, 8
assert T['Y'][1] == 2                 # 誤答 2（Yの分だけ）

# qd-cs5-03 空き 35,15,10,20 をコンパクションした後の最大連続領域
free = [35, 15, 10, 20]
assert sum(free) == 80                # 正解 80
assert max(free) == 35 and sum(free) / 4 == 20 and sum(sorted(free)[-2:]) == 55  # 誤答 35,20,55

# qd-cs5-05 ページサイズ16進1000、仮想アドレス16進5C2A の分解
va = 0x5C2A
assert va // 0x1000 == 0x5 and va % 0x1000 == 0xC2A
print('all ok')
