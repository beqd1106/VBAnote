# l-ss4 組み立て（部品は _parts_l-ss4/）
import json, os, sys, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-ss4'))
from sections import SECTIONS
from questions_b import QB
from questions_q import QQ
from questions_d import QD
from cards import UNITS
from hints import HINTS
DOM = 'strategySys'
pos = [0, 1, 2, 3] * 10
random.Random(44).shuffle(pos)
qs = []
for (qid, qt, ch, ex, wr, svc, dif, tags, note), p in zip(QB + QQ + QD, pos):
    others = ch[1:]
    choices = others[:p] + [ch[0]] + others[p:]
    w = {}
    k = 0
    for i in range(4):
        if i == p: continue
        w[str(i)] = wr[k]; k += 1
    qs.append({"id": qid, "question": qt, "choices": choices, "correctAnswers": [p],
               "explanation": ex, "wrongChoiceExplanations": w, "domain": DOM, "service": svc,
               "difficulty": dif, "tags": tags, "beginnerNote": note})
out = {
 "lesson": {"id": "l-ss4", "title": "システムの利用形態と活用評価", "domain": DOM, "estimatedMinutes": 15,
   "summary": "SoRとSoE、エンタープライズサーチ、BYOD・M2M、PDSと情報銀行、マネージドサービス、ゲーミフィケーション、費用対効果分析・メンテナンスコスト・利用者満足度調査を、使い分けと計算まで整理します。",
   "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-ss4", "units": UNITS},
 "hints": HINTS,
 "glossary": [
  {"term": "SoR", "explanation": "取引の事実を正確に記録し、安定稼働を重視するシステムの捉え方。"},
  {"term": "SoE", "explanation": "顧客とのつながりを深め、素早い改善を重視するシステムの捉え方。"},
  {"term": "情報銀行", "explanation": "本人の委任を受け、本人に代わって提供の妥当性を判断し個人データを第三者に提供する事業。"},
  {"term": "マネージドサービス", "explanation": "システムの運用・監視・保守の作業を専門事業者が継続して引き受けるサービス。"},
  {"term": "ゲーミフィケーション", "explanation": "ポイントやバッジなどゲームの要素を業務や学習に取り入れ、意欲を高める手法。"},
  {"term": "メンテナンスコスト", "explanation": "稼働後のシステムを維持するために続いて発生する修正・改修・保守契約などの費用。"},
 ]}
open(os.path.join(D, 'l-ss4.json'), 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1))
print('written', len(qs), 'body', sum(len(s['body']) for s in SECTIONS))
