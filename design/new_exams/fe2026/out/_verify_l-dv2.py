# l-dv2 追加ドリルの確かめ
# 採点の指摘で計算問題（旧 qd-dv2-05 のベロシティ計算）を差し替えたため、計算で答えを確かめる問題は今はない。
# ここでは、計算問題が残っていないことと、正解番号の形だけを確かめる。
import json, os
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, '..', 'drill_out', 'l-dv2.json'), encoding='utf-8'))
Q = {q['id']: q for q in d['questions']}
assert list(Q) == [f'qd-dv2-{i:02d}' for i in range(1, 11)]
for q in Q.values():
    assert len(q['choices']) == 4 and len(q['correctAnswers']) == 1 and 0 <= q['correctAnswers'][0] < 4
    assert 'ポイント' not in ''.join(q['choices']), q['id'] + ' に計算問題が残っている'
print('verify l-dv2 OK')
