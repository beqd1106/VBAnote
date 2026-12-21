# l-sv4 組み立て。部品は _parts_l-sv4/ にある。
import json, os, random, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '_parts_l-sv4')
def load(name):
    sp = importlib.util.spec_from_file_location(name, os.path.join(P, name + '.py'))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

SEC = load('sections').SECTIONS
QS = load('q_basic').QB + load('q_confirm').QC + load('q_drill').QD
UNITS = load('cards').UNITS
DOM = 'mgmtService'

pos = [0, 1, 2, 3] * 10
random.Random(44).shuffle(pos)
questions, hints = [], {}
for q, p in zip(QS, pos):
    wr = list(q['wr'])
    choices = [w[0] for w in wr]
    choices.insert(p, q['ok'])
    wce = {}
    k = 0
    for i in range(4):
        if i == p: continue
        wce[str(i)] = wr[k][1]; k += 1
    kind = q['id'][0]
    questions.append({
        "id": q['id'], "question": q['q'], "choices": choices, "correctAnswers": [p],
        "explanation": q['ex'], "wrongChoiceExplanations": wce, "domain": DOM,
        "service": q['svc'], "difficulty": {'b': 1, 'q': 2, 'd': 3}[kind] if kind != 'b' or 'note' not in q else 1,
        "tags": ["サービスマネジメント", q['tag']],
        "beginnerNote": q.get('note') if kind == 'b' else None,
    })
    hints[q['id']] = q['hint']

out = {
    "lesson": {"id": "l-sv4", "title": "サービスマネジメント：目標と提供管理", "domain": DOM, "estimatedMinutes": 15,
               "summary": "サービスマネジメントシステムと要求事項、SLA・SLO・SLIの関係と稼働率の計算、需要管理、SPOCとサービス要求管理、サービスの移行と受入れ基準、リリース及び展開管理、可用性・継続管理、サービスの報告を区別して学びます。",
               "sections": SEC},
    "questions": questions,
    "cards": {"id": "l-sv4", "units": UNITS},
    "hints": hints,
    "glossary": [
        {"term": "サービスマネジメントシステム", "explanation": "サービスの計画から改善までを組織の仕組みとしてPDCAで回す枠組み。要求事項はJIS Q 20000-1。"},
        {"term": "SLO", "explanation": "サービスレベル目標。SLIとして測る指標について目指す目標値。"},
        {"term": "SLI", "explanation": "サービスレベル指標。品質を表すために実際に測る指標とその測定値。"},
        {"term": "SPOC", "explanation": "単一窓口。利用者の問合せや依頼を一か所で受け付ける考え方。"},
        {"term": "サービス受入れ基準", "explanation": "新しいサービスを運用に入れてよいかを判断する基準。設計段階で決め移行前に確かめる。"},
    ],
}
json.dump(out, open(os.path.join(D, 'l-sv4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(questions), {i: pos.count(i) for i in range(4)})
