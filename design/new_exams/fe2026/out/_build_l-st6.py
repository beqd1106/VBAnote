import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-st6'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS
EASY = {'b-st6-01', 'b-st6-02', 'b-st6-04', 'b-st6-07', 'b-st6-12', 'b-st6-13', 'b-st6-15'}
def mk(x, kind):
    pos = x['pos']; ch = [None] * 4; wce = {}
    ch[pos] = x['c']
    for i, (t, r) in zip([i for i in range(4) if i != pos], x['w']):
        ch[i] = t; wce[str(i)] = r
    diff = {'b': 1 if x['id'] in EASY else 2, 'q': 2 if x['id'] < 'q-st6-08' else 3, 'd': 3}[kind]
    return {"id": x['id'], "question": x['q'], "choices": ch, "correctAnswers": [pos],
            "explanation": x['e'], "wrongChoiceExplanations": wce, "domain": "strategy",
            "service": x['svc'], "difficulty": diff, "tags": x['tags'],
            "beginnerNote": x.get('note') if kind == 'b' else None}
qs = [mk(x, 'b') for x in QB] + [mk(x, 'q') for x in QQ] + [mk(x, 'd') for x in QD]
hints = {x['id']: x['h'] for x in QB + QQ + QD}
out = {
 "lesson": {"id": "l-st6", "title": "業務分析とデータ利活用", "domain": "strategy", "estimatedMinutes": 18,
            "summary": "定量発注方式と定期発注方式、経済的発注量の計算、アソシエーション分析の支持度・信頼度・リフト値、抜き取り検査のOC曲線、PTS法とワークサンプリング法を、小さな数の計算で学びます。",
            "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-st6", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "経済的発注量（EOQ）", "explanation": "発注費用と保管費用の合計が最小になる1回の発注量"},
  {"term": "発注点", "explanation": "発注のきっかけにする在庫量。調達期間中の使用量に安全在庫を足して決める"},
  {"term": "信頼度", "explanation": "条件部を含む取引のうち、結論部も含む取引の割合"},
  {"term": "リフト値", "explanation": "信頼度を結論部の出現割合で割った値。1より大きければ関連あり"},
  {"term": "OC曲線", "explanation": "横軸にロットの不良率、縦軸に合格確率をとった抜き取り検査の特性曲線"},
  {"term": "ワークサンプリング法", "explanation": "瞬間観測を多数回行い、状態の比率から時間の割合を推定する方法"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-st6.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs), sum(len(s['body']) for s in SECTIONS), len(out['lesson']['summary']))
