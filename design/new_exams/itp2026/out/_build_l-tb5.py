import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-tb5'))
from sections import SECTIONS
from q_basic import QB
from q_check import QQ
from q_drill import QD
from cards import UNITS, HINTS, GLOSSARY

DOM = "techBase"
qs = []
for (i, q, ch, ca, ex, w, svc, tags, bn, diff) in QB + QQ + QD:
    qs.append({"id": i, "question": q, "choices": ch, "correctAnswers": [ca], "explanation": ex,
               "wrongChoiceExplanations": {str(k): v for k, v in sorted(w.items())},
               "domain": DOM, "service": svc, "difficulty": diff, "tags": tags, "beginnerNote": bn})
out = {
 "lesson": {"id": "l-tb5", "title": "プログラムの読み方：代入・データ型・関数とデータ記述言語", "domain": DOM,
            "estimatedMinutes": 15,
            "summary": "擬似言語のプログラムを読むための代入・注釈・データ型、引数と戻り値、メインルーチンとサブルーチン、字下げや命名規則などのコーディング標準、XMLとJSONの書き方を学びます。",
            "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-tb5", "units": UNITS},
 "hints": HINTS,
 "glossary": GLOSSARY,
}
json.dump(out, open(os.path.join(D, 'l-tb5.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs))
