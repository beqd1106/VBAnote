# l-th10 追加ドリルの計算問題の確かめ（qd-th10-01・02・03）
import json, os

def ngrams(s, n):
    return [s[i:i + n] for i in range(len(s) - n + 1)]

D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, '..', 'drill_out', 'l-th10.json'), encoding='utf-8'))
Q = {q['id']: q for q in d['questions']}

# qd-th10-01: 「ゆきだるま」の文字3-gram
g = ngrams('ゆきだるま', 3)
assert g == ['ゆきだ', 'きだる', 'だるま']
q = Q['qd-th10-01']
assert q['choices'][q['correctAnswers'][0]] == ''.join(f'「{x}」' for x in g)
assert ngrams('ゆきだるま', 2) == ['ゆき', 'きだ', 'だる', 'るま']  # 誤答（2-gram）

# qd-th10-02: 「とうきょうえき」(7文字) の文字3-gramの数
s = 'とうきょうえき'
assert len(s) == 7
n3 = len(ngrams(s, 3))
assert n3 == 5 and ngrams(s, 3)[0] == 'とうき' and ngrams(s, 3)[-1] == 'うえき'
q = Q['qd-th10-02']
assert q['choices'][q['correctAnswers'][0]] == f'{n3}組'
assert len(s) // 3 == 2 and -(-len(s) // 3) == 3 and len(ngrams(s, 2)) == 6  # 誤答の数え方

# qd-th10-03: 肯定文と否定文の文字2-gramの重なり（Jaccard）が高いこと
a, b = 'この機能は無料で利用できます', 'この機能は無料で利用できません'
A, B = set(ngrams(a, 2)), set(ngrams(b, 2))
j = len(A & B) / len(A | B)
print('jaccard', round(j, 3))
assert j > 0.7
assert Q['qd-th10-03']['correctAnswers'] == [0]
print('all ok')
