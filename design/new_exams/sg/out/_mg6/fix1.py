import os
D = os.path.dirname(os.path.abspath(__file__))
def sub(fn, a, b):
    p = os.path.join(D, fn); s = open(p, encoding='utf8').read()
    assert a in s, (fn, a[:20]); open(p, 'w', encoding='utf8').write(s.replace(a, b))
sub('build.py', 'from sec import', 'from sec2 import')
sub('qb.py', '"サイバーセキュリティ対策を機能ごとに整理する枠組みであるサイバーセキュリティフレームワーク（CSF）"', '"サイバーセキュリティ対策を機能ごとに整理する、サイバーセキュリティフレームワーク"')
sub('qd.py', '"IPAのSECURITY ACTIONで基本的な取組を宣言し、中小企業向けガイドラインの自社診断で現状を確かめて、段階的に進める"', '"SECURITY ACTIONで基本の取組を宣言し、ガイドラインの自社診断で現状を確かめて進める"')
sub('cards.py', 'P("サイバーセキュリティ経営ガイドライン",', 'P("経営ガイドライン",')
