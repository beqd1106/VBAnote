import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sec import SECTIONS
from qs_b import B
from qs_q import Q, D
from cards import UNITS

FIXSVC = {"規程の階層": "規程の階層構造", "対策基準": "対策基準の役割", "例外の規程": "例外の規程と承認",
          "教育の規程": "教育の規程の内容", "罰則の規程": "罰則の規程の役割"}
# 基礎問題の一部を、言葉合わせで解けないように修正
PATCH = {
 "b-mg4-05": {"correct": "特に厳しく守る情報の指定の基準、アクセスできる人、持出しと廃棄の方法",
              "hint": "「何を」ではなく「誰が・どこまで」扱えるかを決める軸で考えます。情報全般の分類とは、対象の広さが違います。"},
 "b-mg4-06": {"correct": "作成から廃棄までの流れ、版の管理、保存期間"},
}

items = []
for t in B:
    (i, q, c, w, ex, x, svc, tags, bn, hint) = t
    p = PATCH.get(i, {})
    items.append(dict(id=i, question=q, correct=p.get("correct", c), wrong=w, ex=ex, x=x, svc=FIXSVC.get(svc, svc), tags=tags, bn=bn, hint=p.get("hint", hint), diff=1 if int(i[-2:]) <= 8 else 2))
for t in Q + D:
    (i, q, c, w, ex, x, svc, tags, hint, diff) = t
    items.append(dict(id=i, question=q, correct=c, wrong=w, ex=ex, x=x, svc=FIXSVC.get(svc, svc), tags=tags[:3], bn=None, hint=hint, diff=diff))

qs, hints = [], {}
for n, it in enumerate(items):
    pos = (n + n // 4) % 4
    ch = list(it["wrong"]); ch.insert(pos, it["correct"])
    wr = {}; k = 0
    for j in range(4):
        if j == pos: continue
        wr[str(j)] = it["x"][k]; k += 1
    qs.append({"id": it["id"], "question": it["question"], "choices": ch, "correctAnswers": [pos],
               "explanation": it["ex"], "wrongChoiceExplanations": wr, "domain": "mgmt", "service": it["svc"],
               "difficulty": it["diff"], "tags": it["tags"], "beginnerNote": it["bn"]})
    hints[it["id"]] = it["hint"]

glossary = [
 {"term": "情報セキュリティ方針", "explanation": "経営層が示す、情報セキュリティへの基本的な考え方と方向性。規程の最上位。"},
 {"term": "対策基準", "explanation": "方針を実現するために、組織が守るべきルールと水準を決めたもの。"},
 {"term": "実施手順書", "explanation": "対策基準を満たすために、現場が行う具体的な操作や作業の順番を書いたもの。"},
 {"term": "例外の規程", "explanation": "規程どおりにできないとき、理由・期間・代替策を示して承認を得る手続を定める。"},
 {"term": "規則更新の規程", "explanation": "規程を見直して改訂する時期や手続、版管理や周知の方法を定めた決まり。"},
 {"term": "SNS利用ポリシー", "explanation": "公式アカウントの運用と、従業員の私的な利用で守ることを決めた決まり。"},
]
out = {"lesson": {"id": "l-mg4", "title": "情報セキュリティの規程づくり", "domain": "mgmt", "estimatedMinutes": 20,
        "summary": "方針・対策基準・手順の階層から、情報管理や事故対応、例外、更新、SNS利用までの規程を学び、守られないルールを見直す部門リーダーの動き方を身につけます。",
        "sections": SECTIONS},
       "questions": qs, "cards": {"id": "l-mg4", "units": UNITS}, "hints": hints, "glossary": glossary}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l-mg4.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved", len(qs))
