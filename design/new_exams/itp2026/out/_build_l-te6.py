import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-te6'))
from sections import SECTIONS
from q_basic import QB
from q_check import QQ
from q_drill import QD
from cards import UNITS, HINTS, GLOSSARY

DOM = "techElement"
qs = []
for (i, q, ch, ca, ex, w, svc, tags, bn, diff) in QB + QQ + QD:
    qs.append({"id": i, "question": q, "choices": ch, "correctAnswers": [ca], "explanation": ex,
               "wrongChoiceExplanations": {str(k): v for k, v in sorted(w.items())},
               "domain": DOM, "service": svc, "difficulty": diff, "tags": tags, "beginnerNote": bn})
out = {
 "lesson": {"id": "l-te6", "title": "ネットワークの階層と通信サービス：OSI参照モデル・プロトコル・モバイルとIoT", "domain": DOM,
            "estimatedMinutes": 15,
            "summary": "OSI基本参照モデルの7つの層の役割、UDP・NTP・IMAP・MIMEの使い分け、デフォルトゲートウェイとSDN、MVNO・テザリング・eSIM・ハンドオーバー・ローミング、IoT向けのLPWAとビーコンを学びます。",
            "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-te6", "units": UNITS},
 "hints": HINTS,
 "glossary": GLOSSARY,
}
json.dump(out, open(os.path.join(D, 'l-te6.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs))
