import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-te8'))
from sections import SECTIONS
from q_basic import QB
from q_check import QQ
from q_drill import QD
from cards import UNITS, HINTS, GLOSSARY

DOM = "techElement"
qs = []
for (i, q, correct, wrongs, ex, svc, tags, bn, diff, pos) in QB + QQ + QD:
    ch = [w for w, _ in wrongs]
    ch.insert(pos, correct)
    why = [y for _, y in wrongs]
    wce = {}
    k = 0
    for idx in range(4):
        if idx == pos: continue
        wce[str(idx)] = why[k]; k += 1
    qs.append({"id": i, "question": q, "choices": ch, "correctAnswers": [pos], "explanation": ex,
               "wrongChoiceExplanations": wce, "domain": DOM, "service": svc, "difficulty": diff,
               "tags": tags, "beginnerNote": bn})
out = {
 "lesson": {"id": "l-te8", "title": "最新のセキュリティ対策と組織運用", "domain": DOM, "estimatedMinutes": 15,
            "summary": "ビジネスメール詐欺・二重脅迫・ファイルレスマルウェアという新しい手口と、ゼロトラスト、EDR・SIEM、SOC・CSIRT、FIDO・パスキー・リスクベース認証、クリアデスク・クリアスクリーン、ISMAP・PCI DSSを区別して学びます。",
            "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-te8", "units": UNITS},
 "hints": HINTS,
 "glossary": GLOSSARY,
}
json.dump(out, open(os.path.join(D, 'l-te8.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs), 'body', sum(len(s['body']) for s in SECTIONS), 'summary', len(out['lesson']['summary']))
