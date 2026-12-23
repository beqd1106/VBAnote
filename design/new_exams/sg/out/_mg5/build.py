import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sec import S
from qb import B
from qq import QQ
from qd import DD
from cards import UNITS
POS = [1,3,0,2,2,0,3,1,0,2,1,3,3,1,0] + [2,0,3,1,3,1,0,2,1,3,2,0,0,2,1] + [3,2,1,0,2,3,0,1,3,2]
allq = B + QQ + DD
assert len(allq) == 40
qs = []; hints = {}
for q, p in zip(allq, POS):
    ch = list(q['w']); ch.insert(p, q['c'])
    wx = {}; k = 0
    for i in range(4):
        if i == p: continue
        wx[str(i)] = q['we'][k]; k += 1
    qs.append({"id": q['id'], "question": q['q'], "choices": ch, "correctAnswers": [p], "explanation": q['ex'],
               "wrongChoiceExplanations": wx, "domain": "mgmt", "service": q['svc'], "difficulty": q['diff'],
               "tags": q['tags'], "beginnerNote": q['note']})
    hints[q['id']] = q['hint']
out = {"lesson": {"id": "l-mg5", "title": "ISMSと管理策の体系", "domain": "mgmt", "estimatedMinutes": 18,
        "summary": "ISMSの適用範囲・運用・内部監査・是正処置・認証と、27001・27002の管理策の4区分、予防・検知・是正のタイプ、ガバナンスとクラウドの規格を整理します。",
        "sections": [{"heading": h, "body": b} for h, b in S]},
       "questions": qs, "cards": {"id": "l-mg5", "units": UNITS}, "hints": hints,
       "glossary": [
           {"term": "適用範囲（スコープ）", "explanation": "ISMSの対象にする部門・拠点・業務・システムの線引き。"},
           {"term": "是正処置", "explanation": "不適合の原因を取り除き、同じ不適合の再発を防ぐ手立て。"},
           {"term": "適用宣言書", "explanation": "必要な管理策と実施状況、採用しない場合の理由を示す文書。"},
           {"term": "管理策タイプ", "explanation": "管理策が働く段階で分けた、予防・検知・是正の3つ。"},
           {"term": "マネジメントレビュー", "explanation": "経営層が、決めた間隔でISMS全体の方針や資源を見直す活動。"}]}
json.dump(out, open(os.path.join(HERE, '..', 'l-mg5.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
