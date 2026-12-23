import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _op5_sections import SECTIONS
from _op5_qb import B
from _op5_qq import QQ
from _op5_qd import QD
from _op5_cards import UNITS, GLOSSARY

ab = 'op5'
qs, hints = [], {}
for pre, lst in (('b', B), ('q', QQ), ('d', QD)):
    assert len(lst) == (10 if pre == 'd' else 15), (pre, len(lst))
    for i, x in enumerate(lst, 1):
        qid = f'{pre}-{ab}-{i:02d}'
        choices = list(x['w'])
        choices.insert(x['pos'], x['c'])
        widx = [j for j in range(4) if j != x['pos']]
        we = {str(widx[k]): x['we'][k] for k in range(3)}
        qs.append({"id": qid, "question": x['q'], "choices": choices, "correctAnswers": [x['pos']],
                   "explanation": x['ex'], "wrongChoiceExplanations": we, "domain": x['dom'],
                   "service": x['svc'], "difficulty": x['diff'] if pre != 'b' else (1 if i <= 8 else 2),
                   "tags": x['tags'], "beginnerNote": x['bn'] if pre == 'b' else None})
        hints[qid] = x['hint']
d = {"lesson": {"id": "l-op5", "title": "ケース：インシデントが起きたとき", "domain": "mgmt", "estimatedMinutes": 25,
                "summary": "インシデントの発見、トリアージ、初動、分析と復旧、証拠保全、法令に基づく報告と本人通知、再発防止までを、部門のリーダーの場面で学びます。",
                "sections": [{"heading": h, "body": b} for h, b in SECTIONS]},
     "questions": qs, "cards": {"id": "l-op5", "units": UNITS}, "hints": hints, "glossary": GLOSSARY}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l-op5.json')
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs))
