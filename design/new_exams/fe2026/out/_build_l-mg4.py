import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-mg4'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS

EASY = {'b-mg4-01', 'b-mg4-02', 'b-mg4-06', 'b-mg4-09', 'b-mg4-10'}
def mk(x, kind):
    pos = x['pos']; ch = [None] * 4; wce = {}
    ch[pos] = x['c']
    others = [i for i in range(4) if i != pos]
    for i, (t, r) in zip(others, x['w']):
        ch[i] = t; wce[str(i)] = r
    diff = {'b': 1 if x['id'] in EASY else 2, 'q': 3 if x['id'] in ('q-mg4-07', 'q-mg4-09', 'q-mg4-10', 'q-mg4-11', 'q-mg4-12') else 2, 'd': 3}[kind]
    return {"id": x['id'], "question": x['q'], "choices": ch, "correctAnswers": [pos],
            "explanation": x['e'], "wrongChoiceExplanations": wce, "domain": "mgmt",
            "service": x['svc'], "difficulty": diff, "tags": x['tags'],
            "beginnerNote": x.get('note') if kind == 'b' else None}

qs = [mk(x, 'b') for x in QB] + [mk(x, 'q') for x in QQ] + [mk(x, 'd') for x in QD]
hints = {x['id']: x['h'] for x in QB + QQ + QD}
out = {
 "lesson": {"id": "l-mg4", "title": "プロジェクトの計画と変更", "domain": "mgmt", "estimatedMinutes": 18,
            "summary": "プロジェクトスポンサーとPMO、テーラリング、スコープ規定書とWBS辞書、OBSとチャネル数、PDMとリード・ラグ、LOC法・COCOMO・コストベースライン、CCBと変更登録簿による変更の管理を学びます。",
            "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-mg4", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "テーラリング", "explanation": "組織の標準の進め方や成果物を、案件の規模やリスクに合わせて取捨選択し調整すること"},
  {"term": "WBS辞書", "explanation": "WBSの各要素の作業内容・担当・日程・コストなどを詳しく記した文書"},
  {"term": "PDM", "explanation": "作業をノードで表し、4種類の依存関係で結ぶスケジュールの図法"},
  {"term": "COCOMO", "explanation": "規模を入力に、統計に基づく式と補正係数で工数や期間を求める見積りモデル"},
  {"term": "コストベースライン", "explanation": "期間ごとに割り振った承認済みの予算。実績と比べる基準になる"},
  {"term": "CCB", "explanation": "変更管理委員会。変更要求を審査し、承認か却下かを決める会議体"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-mg4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs), sum(len(s['body']) for s in SECTIONS), len(out['lesson']['summary']))
