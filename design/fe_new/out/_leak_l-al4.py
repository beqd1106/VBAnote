# -*- coding: utf-8 -*-
# scan.py と同じ判定を out/l-al4.json に当てる（scan.py は Resources だけを見るため）
import json, re, os, sys
sys.stdout.reconfigure(encoding='utf-8')
P = re.compile(r'[（(][^（）()]*[)）]')
def core(s): return re.sub(r'^(AWS|Amazon)\s*', '', P.sub('', s)).strip()
def inner(s): return [m.strip('（）()') for m in P.findall(s)]
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l-al4.json'), encoding='utf-8'))
bad = 0
for q in d['questions']:
    ca = q['correctAnswers']; ch = q['choices']; wrong = [ch[i] for i in range(4) if i not in ca]
    terms = []
    for i in ca:
        terms += [t for t in [core(ch[i])] + inner(ch[i]) if len(t) >= 2]
        terms += re.findall(r'[A-Z][A-Za-z0-9]{1,}', ch[i])
    terms = [t for t in set(terms) if not any(t in w for w in wrong) and t not in q['question']]
    h = d['hints'][q['id']]
    for t in terms:
        if t in h: print(q['id'], 'hint has', t); bad += 1
        for j, r in q['wrongChoiceExplanations'].items():
            if t in r: print(q['id'], 'reason', j, 'has', t); bad += 1
    # 1文字の正解（数字）も目視用に警告
    c = ch[ca[0]]
    if len(c) == 1:
        for j, r in q['wrongChoiceExplanations'].items():
            if c in r: print('  (注意:1文字)', q['id'], j, repr(c), '->', r[:50])
        if c in h: print('  (注意:1文字 hint)', q['id'], c, h)
print('flagged', bad)
