# -*- coding: utf-8 -*-
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l-ct7.json'), encoding='utf-8'))
for q in d['questions']:
    c = q['choices']; a = q['correctAnswers'][0]
    o = max(len(x) for i, x in enumerate(c) if i != a)
    if len(c[a]) - o >= 3:
        print(q['id'], [len(x) for x in c], '正解', a)
