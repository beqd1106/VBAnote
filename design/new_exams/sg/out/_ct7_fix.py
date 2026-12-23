# -*- coding: utf-8 -*-
import os
D_ = os.path.dirname(os.path.abspath(__file__))

def rw(name, a, b):
    p = os.path.join(D_, name)
    s = open(p, encoding='utf-8').read()
    assert a in s, (name, a)
    open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b, 1))

rw('_ct7_build.py', 'from _ct7_cards import UNITS\n', 'from _ct7_cards import UNITS\nfrom _ct7_add import ADD\n')
rw('_ct7_build.py', '"explanation": expl,', '"explanation": expl + ADD[f\'{kind}-{i:02d}\'],')
rw('_ct7_build.py', 'import json, os, sys, random, collections', 'import json, os, sys, random')
rw('_ct7_qb.py', '"エラー処理"', '"エラー表示の扱い"')
rw('_ct7_qb.py', '"脆弱性診断", 1', '"脆弱性診断の目的", 1')
rw('_ct7_qb.py', '"侵入テスト"', '"侵入テストの目的"')
a = 'AI の判定は参考として使い、重大度の最終判断と対応の決定は、担当者が行います。'
rw('_ct7_sections.py', a, a + '低いと判定された警告も、抜き取りなどで人が確認すると、見逃しに気づけます。')
