# l-mg5 の部品（_parts_l-mg5/）を組み立てて out/l-mg5.json を書く
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-mg5'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS
from hints import HINTS

out = {
 "lesson": {"id": "l-mg5", "title": "サービスの目標と運用管理", "domain": "mgmt", "estimatedMinutes": 15,
  "summary": "測る値のSLIと目標のSLO、サービスポートフォリオ・パイプライン・カタログ、ソフトウェア資産とライセンス、需要と容量・能力の管理、標準変更と緊急変更、サービス受入れ基準、ジョブスケジューリングとサーバ室の空調を学びます。",
  "sections": SECTIONS},
 "questions": QB + QQ + QD,
 "cards": {"id": "l-mg5", "units": UNITS},
 "hints": HINTS,
 "glossary": [
  {"term": "SLI（サービスレベル指標）", "explanation": "サービスの状態を表すために実際に測る値。正常応答の割合や応答時間など"},
  {"term": "SLO（サービスレベル目標）", "explanation": "SLIが達するべき水準を、指標・値・期間をそろえて決めた目標値"},
  {"term": "サービスポートフォリオ", "explanation": "計画中・開発中・稼働中・廃止まで、提供者が管理するサービス全体の一覧"},
  {"term": "サービスカタログ", "explanation": "提供中のサービスの内容・意図した成果・依存関係を顧客向けに文書にしたもの"},
  {"term": "標準変更", "explanation": "低リスクで手順が確立し、その手順が事前に承認されている変更"},
  {"term": "コールドアイル・ホットアイル", "explanation": "ラックの吸気側どうしが向き合う冷気の通路と、排気側どうしが向き合う暖気の通路"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-mg5.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(out['questions']))
