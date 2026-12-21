import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-cs5'))
from sections import SECTIONS
from q_basic import QB
from q_check import QQ
from q_drill import QD
from cards import UNITS, HINTS, GLOSSARY

DOM = "techSystem"
qs = []
for (i, q, cor, wrongs, reasons, ex, svc, tags, bn, diff, pos) in QB + QQ + QD:
    assert len(wrongs) == 3 and len(reasons) == 3, i
    ch = list(wrongs); ch.insert(pos, cor)
    w = {}
    k = 0
    for idx in range(4):
        if idx == pos: continue
        w[str(idx)] = reasons[k]; k += 1
    qs.append({"id": i, "question": q, "choices": ch, "correctAnswers": [pos], "explanation": ex,
               "wrongChoiceExplanations": w,
               "domain": DOM, "service": svc, "difficulty": diff, "tags": tags, "beginnerNote": bn})
out = {
 "lesson": {"id": "l-cs5", "title": "処理形態と仮想化：集中・分散処理、VDI、ライブマイグレーション", "domain": DOM,
            "estimatedMinutes": 15,
            "summary": "集中処理と分散処理、レプリケーション、対話型・リアルタイム・バッチの利用形態、VDIとライブマイグレーションを学び、最後にファイル管理の基本とGPL・コピーレフトを確認します。",
            "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-cs5", "units": UNITS},
 "hints": HINTS,
 "glossary": GLOSSARY,
}
json.dump(out, open(os.path.join(D, 'l-cs5.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs))
