# l-st8 組み立て：_parts_l-st8/ の部品から out/l-st8.json を作る
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-st8'))
from sections import SECTIONS
from q_basic import QB
from q_check import QC
from q_drill import QD
from cards import UNITS
from hints import HINTS
qs = []
for (i, q, ch, a, ex, w, sv, df, tg, bn) in QB + QC + QD:
    qs.append({"id": i, "question": q, "choices": ch, "correctAnswers": [a], "explanation": ex,
               "wrongChoiceExplanations": {str(k): v for k, v in w.items()}, "domain": "strategy",
               "service": sv, "difficulty": df, "tags": tg, "beginnerNote": bn})
d = {"lesson": {"id": "l-st8", "title": "投資評価とお金の計算", "domain": "strategy", "estimatedMinutes": 15,
                "summary": "お金の時間価値を踏まえ、割引率と割引係数で将来の現金を現在価値に直す方法を学びます。割引キャッシュフローからNPVとIRRを計算し、回収期間法との違いも区別します。",
                "sections": SECTIONS},
     "questions": qs, "cards": {"id": "l-st8", "units": UNITS}, "hints": HINTS,
     "glossary": [
        {"term": "現在価値", "explanation": "将来受け取る金額を、割引率を使って今の時点の価値に直したもの"},
        {"term": "割引率", "explanation": "将来の金額を現在価値に直すときに使う率。会社が求める収益率などを基に決める"},
        {"term": "割引キャッシュフロー（DCF）", "explanation": "将来の各期のキャッシュフローを割引率で現在価値に直したもの"},
        {"term": "正味現在価値（NPV）", "explanation": "将来キャッシュフローの現在価値の合計から初期投資額を引いた金額"},
        {"term": "内部収益率（IRR）", "explanation": "投資案のNPVがちょうどゼロになる割引率"}]}
json.dump(d, open(os.path.join(D, 'l-st8.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs))
