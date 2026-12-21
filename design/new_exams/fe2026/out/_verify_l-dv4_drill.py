# l-dv4 追加ドリルの計算問題の答えを確かめる
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
Q = {q['id']: q for q in json.load(open(os.path.join(D, '..', 'drill_out', 'l-dv4.json'), encoding='utf-8'))['questions']}

# qd-dv4-02 トレーサビリティマトリクス：印の無い行と印の無い列
reqs = ['R1', 'R2', 'R3', 'R4', 'R5']
tests = ['T1', 'T2', 'T3', 'T4', 'T5', 'T6']
marks = {'R1': {'T1'}, 'R2': {'T2', 'T3'}, 'R3': set(), 'R4': {'T4'}, 'R5': {'T4', 'T5'}}
empty_rows = [r for r in reqs if not marks[r]]
empty_cols = [t for t in tests if not any(t in marks[r] for r in reqs)]
assert empty_rows == ['R3'] and empty_cols == ['T6']
q = Q['qd-dv4-02']
assert q['choices'][q['correctAnswers'][0]] == f'{empty_rows[0]} と {empty_cols[0]}'

# qd-dv4-04 ベロシティ：完了分だけ合計（持ち越し6は除く）
done = [3, 5, 8, 8]
velocity = sum(done)
remaining = 120
assert remaining % velocity == 0
ans = remaining // velocity
assert ans == 5
q = Q['qd-dv4-04']
assert q['choices'][q['correctAnswers'][0]] == f'{ans}スプリント'
# 誤答の出どころ
assert remaining // len(done) == 30 and remaining // max(done) == 15 and remaining // (velocity + 6) == 4
print('l-dv4 drill verify OK')
