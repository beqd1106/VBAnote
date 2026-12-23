# -*- coding: utf-8 -*-
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sec import SECTIONS
from qs_b import B
from qs_q import Q
from qs_d import D
from cards import UNITS

POS = [2,0,3,1,1,3,0,2,3,1,2,0,0,2,1,
       1,3,0,2,2,0,3,1,0,3,1,2,3,1,0,
       2,1,3,0,1,3,0,2,3,0]
ALL = B + Q + D
assert len(ALL) == 40 and len(POS) == 40
qs = []
for (qid, qu, ans, wr, ex, xs, hint, svc, diff, tags, bn), p in zip(ALL, POS):
    ch = list(wr); ch.insert(p, ans)
    wex = {}; k = 0
    for i in range(4):
        if i == p: continue
        wex[str(i)] = xs[k]; k += 1
    if qid.startswith('b-') and bn is None: bn = "用語の意味を確かめましょう。"
    qs.append({"id": qid, "question": qu, "choices": ch, "correctAnswers": [p], "explanation": ex,
               "wrongChoiceExplanations": wex, "domain": "threat", "service": svc, "difficulty": diff,
               "tags": tags, "beginnerNote": bn if qid.startswith('b-') else None})
hints = {x[0]: x[6] for x in ALL}
gl = [
 {"term": "中間者攻撃", "explanation": "通信の途中に攻撃者が入り込み、やり取りを盗み見たり書き換えたりする攻撃。"},
 {"term": "DDoS攻撃", "explanation": "多数の機器から分散して大量のリクエストを送り、サービスを使えなくする攻撃。"},
 {"term": "ゼロデイ攻撃", "explanation": "修正プログラムの公開前の脆弱性を突く攻撃。更新の適用では防げない。"},
 {"term": "サプライチェーン攻撃", "explanation": "開発や配布の流れに不正を入れ、正規の更新として利用者に届ける攻撃。"},
 {"term": "プロンプトインジェクション", "explanation": "AIへの指示に細工して意図しない動作をさせる攻撃。直接と間接がある。"},
 {"term": "データポイズニング", "explanation": "AIの学習や参照のデータに誤った情報を混ぜ、出力を歪める攻撃。"},
]
out = {"lesson": {"id": "l-th3", "title": "攻撃の手口（人と信頼・サービス妨害・供給網）", "domain": "threat", "estimatedMinutes": 25,
                  "summary": "通信や名前の偽装、フィッシングや標的型攻撃、DDoS、供給網とゼロデイ、AIを使う攻撃とAIへの攻撃を、現場の判断と合わせて学びます。",
                  "sections": SECTIONS},
       "questions": qs, "cards": {"id": "l-th3", "units": UNITS}, "hints": hints, "glossary": gl}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'l-th3.json')
json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved', sum(len(s['body']) for s in SECTIONS))
