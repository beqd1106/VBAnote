# -*- coding: utf-8 -*-
import os
here = os.path.dirname(os.path.abspath(__file__))
def sub(name, old, new):
    p = os.path.join(here, name)
    s = open(p, encoding='utf-8').read()
    assert old in s, (name, old)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s.replace(old, new))
sub('build.py', " or 'x' == 'y'", '')
sub('qq.py', '支払いを伴う予約は、担当者が内容を確かめて承認した後に実行する', '支払いを伴う予約は、担当者が確かめて承認してから実行する')
