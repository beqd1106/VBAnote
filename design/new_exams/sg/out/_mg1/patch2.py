import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('qs_q.py', encoding='utf8').read()
a = '企画の段階から個人情報の担当者に相談して組み込みます。'
assert a in s
open('qs_q.py', 'w', encoding='utf8').write(s.replace(a, '企画の段階から個人情報の担当者に相談して、設計に組み込みます。', 1))
os.system('python -I build.py')
d = json.load(open('../l-mg1.json', encoding='utf8'))
for q in d['questions']:
    c = q['choices'][q['correctAnswers'][0]]
    if len(c) <= 12:
        for k, v in q['wrongChoiceExplanations'].items():
            if c in v: print('x contains correct', q['id'], c)
    if not 80 <= len(q['explanation']) <= 220: print('len', q['id'])
