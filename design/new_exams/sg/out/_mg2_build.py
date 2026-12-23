import json, os, importlib.util

D = os.path.dirname(os.path.abspath(__file__))


def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(D, n + '.py'))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


S = load('_mg2_sections')
Q = load('_mg2_q')
C = load('_mg2_cards')
lesson = {"id": "l-mg2", "title": "情報資産とリスクアセスメント", "domain": "mgmt", "estimatedMinutes": 18,
          "summary": "情報資産と台帳、機密性・完全性・可用性による価値の評価、リスクの種類、リスク基準と所有者、特定・分析・評価の流れ、定性的・定量的分析を、部門の場面で学びます。",
          "sections": S.SECTIONS}
d = {"lesson": lesson, "questions": Q.QS, "cards": {"id": "l-mg2", "units": C.UNITS},
     "hints": Q.H, "glossary": C.GLOSSARY}
json.dump(d, open(os.path.join(D, 'l-mg2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('summary', len(lesson['summary']))
for u in C.UNITS:
    for c in u['cards']:
        if c['t'] == 'point' and (len(c['body']) > 150 or len(c['head']) > 16 or len(c.get('ex', '')) > 80):
            print('LONG', c['head'], len(c['body']), len(c.get('ex', '')))
