# l-te8 追加ドリルの計算・トレースの確かめ
import json, os

def destuff(bits):
    out, run, skip = [], 0, False
    for b in bits:
        if skip:
            assert b == '0'
            skip = False; run = 0
            continue
        out.append(b)
        run = run + 1 if b == '1' else 0
        if run == 5: skip = True
    return ''.join(out)

def stuff(bits):
    out, run = [], 0
    for b in bits:
        out.append(b)
        run = run + 1 if b == '1' else 0
        if run == 5: out.append('0'); run = 0
    return ''.join(out)

# qd-te8-06
ans = destuff('0111110111110')
assert ans == '01111111111', ans
assert stuff(ans) == '0111110111110'
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'drill_out', 'l-te8.json')
q = {x['id']: x for x in json.load(open(p, encoding='utf-8'))['questions']}['qd-te8-06']
assert q['choices'][q['correctAnswers'][0]] == ans
for i, c in enumerate(q['choices']):
    if i != q['correctAnswers'][0]: assert c != ans
print('OK')
