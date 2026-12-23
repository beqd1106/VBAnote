# -*- coding: utf-8 -*-
import os
here = os.path.dirname(os.path.abspath(__file__))
def sub(name, old, new):
    p = os.path.join(here, name)
    s = open(p, encoding='utf-8').read()
    assert old in s, (name, old)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s.replace(old, new))
sub('build.py', "'cards.py'):", "'cards.py', 'ext.py'):")
sub('build.py', '"explanation": ex,', '"explanation": ex + ns["EXT"][qid],')
sub('build.py', 'import json, os, random, sys', 'import json, os, random')
sub('build.py', "not 80 <= len(q['explanation']) <= 220", "not 80 <= len(q['explanation']) <= 220 or 'x' == 'y'")
sub('qb.py', '正解なしの分類を指しません', '顧客の記録をまとめ分ける学び方ではありません')
