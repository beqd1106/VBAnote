import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sec2 import SECTIONS
from qb import B, B_POS
from qq import Q, Q_POS
from qd import D, D_POS
from cards import CARDS, GLOSS

SWAP = {"d-mg6-02": 1, "d-mg6-03": 0, "d-mg6-05": 1, "d-mg6-06": 0, "d-mg6-08": 2, "d-mg6-09": 1, "d-mg6-10": 1}

def mk(items, pos):
    qs, hints = [], {}
    for t, p in zip(items, pos):
        qid, qu, cor, wr, ex, we, sv, df, tg, bn, hint = t
        wr, we = list(wr), list(we)
        if qid in SWAP:
            i = SWAP[qid]
            cor, wr = wr[i], [cor] + [w for k, w in enumerate(wr) if k != i]
        ch, wmap, k = [], {}, 0
        for idx in range(4):
            if idx == p: ch.append(cor)
            else: ch.append(wr[k]); wmap[str(idx)] = we[k]; k += 1
        qs.append({"id": qid, "question": qu, "choices": ch, "correctAnswers": [p], "explanation": ex,
                   "wrongChoiceExplanations": wmap, "domain": "mgmt", "service": sv, "difficulty": df,
                   "tags": tg, "beginnerNote": bn})
        hints[qid] = hint
    return qs, hints

qb, hb = mk(B, B_POS); qq, hq = mk(Q, Q_POS); qd, hd = mk(D, D_POS)
assert len(qb) == 15 and len(qq) == 15 and len(qd) == 10
hints = {**hb, **hq, **hd}
out = {
 "lesson": {"id": "l-mg6", "title": "関係する組織・制度・ガイドライン", "domain": "mgmt", "estimatedMinutes": 22,
            "summary": "情報セキュリティ委員会・CSIRT・SOC、JPCERT/CC・J-CRAT、届出制度、SECURITY ACTIONや経営ガイドラインなど、関係する組織・制度・指針の役割と使い分けを整理する。",
            "sections": [{"heading": h, "body": b.strip()} for h, b in SECTIONS]},
 "questions": qb + qq + qd, "cards": CARDS, "hints": hints, "glossary": GLOSS}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l-mg6.json')
json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', sum(len(s['body']) for s in out['lesson']['sections']), len(out['lesson']['summary']))
