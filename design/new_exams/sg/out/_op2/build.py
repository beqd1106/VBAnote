import json, random, sys, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
from qb import QB
from qq import QQ
from qd import QD
from cards import CARDS
import _op2_sections as S

poss = [0, 1, 2, 3] * 10
random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3).shuffle(poss)
Q = []
H = {}
k = 0
DOM = {"01": "mgmt", "02": "mgmt", "03": "mgmt", "04": "mgmt", "05": "mgmt", "06": "mgmt", "07": "mgmt",
       "08": "control", "09": "control", "10": "control", "11": "control", "12": "gov", "13": "gov",
       "14": "gov", "15": "control"}


def add(id_, dom, q, right, ws, ex, wex, svc, diff, tags, note, hint):
    global k
    p = poss[k]
    k += 1
    ch = list(ws)
    ch.insert(p, right)
    we = {}
    wi = 0
    for i in range(4):
        if i == p:
            continue
        we[str(i)] = wex[wi]
        wi += 1
    Q.append({"id": id_, "question": q, "choices": ch, "correctAnswers": [p], "explanation": ex,
              "wrongChoiceExplanations": we, "domain": dom, "service": svc, "difficulty": diff,
              "tags": tags, "beginnerNote": note})
    H[id_] = hint


for r in QB:
    id_, q, right, ws, ex, wex, svc, diff, tags, note, hint = r
    add(id_, DOM[id_[-2:]], q, right, ws, ex, wex, svc, diff, tags, note, hint)
for r in QQ + QD:
    id_, dom, q, right, ws, ex, wex, svc, diff, tags, hint = r
    add(id_, dom, q, right, ws, ex, wex, svc, diff, tags, None, hint)

GL = [
    {"term": "リスク回避", "explanation": "リスクの原因となる業務や利用そのものを行わないこと。"},
    {"term": "リスク移転", "explanation": "保険や委託契約で損失の負担を分け合う対応。責任は残る。"},
    {"term": "残留リスク", "explanation": "対策を実施したあとに残るリスク。基準内か確かめる。"},
    {"term": "事業影響度分析（BIA）", "explanation": "業務停止の影響を調べ、復旧の順番や目標を決める分析。"},
    {"term": "アンチパスバック", "explanation": "入退室の記録の整合を確かめ、共連れの抑止に役立つ仕組み。"},
]
d = {"lesson": {"id": "l-op2", "title": "ケース：対応策の計画・調達・事業継続", "domain": "mgmt", "estimatedMinutes": 20,
                "summary": "部門のリスクへの対応策の優先順位とリスク対応計画の作り方、情報システムの調達・利用の要求事項、BCPに情報セキュリティの要求が入っているかの点検を、場面で学びます。",
                "sections": S.SECTIONS},
     "questions": Q, "cards": CARDS, "hints": H, "glossary": GL}
out = os.path.join(HERE, '..', 'l-op2.json')
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(collections.Counter(q["correctAnswers"][0] for q in Q))
