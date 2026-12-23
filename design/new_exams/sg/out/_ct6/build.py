import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sections import SECTIONS
from qb import B, Q
from qd import D
from cards import UNITS
from extra import ADD

def build():
    qs = []; hints = {}
    allq = [('b', B), ('q', Q), ('d', D)]
    idx = 0
    for kind, lst in allq:
        for n, t in enumerate(lst, 1):
            question, corr, wr, expl, wexp, svc, tags, diff, bn, hint = t
            pos = (idx * 3 + idx // 4) % 4
            idx += 1
            ch = list(wr); ch.insert(pos, corr)
            wmap = {}
            k = 0
            for i in range(4):
                if i == pos: continue
                wmap[str(i)] = wexp[k]; k += 1
            qid = f'{kind}-ct6-{n:02d}'
            qs.append({"id": qid, "question": question, "choices": ch, "correctAnswers": [pos],
                       "explanation": expl + ADD.get(qid, ''), "wrongChoiceExplanations": wmap, "domain": "control",
                       "service": svc, "difficulty": diff, "tags": tags, "beginnerNote": bn if kind == 'b' else None})
            hints[qid] = hint
    gloss = [
        {"term": "ハイブリッド暗号", "explanation": "本文を共通鍵で、その共通鍵を公開鍵で暗号化し、速さと鍵の渡しやすさを両立する方式。"},
        {"term": "デジタル署名", "explanation": "署名鍵で署名し検証鍵で確かめる。改ざんなし・本人・否認防止を示す仕組み。"},
        {"term": "ハッシュ関数", "explanation": "任意の長さのデータから固定長の値を作る、元に戻せない関数。改ざん検知に使う。"},
        {"term": "危殆化", "explanation": "鍵の漏えいや解読・偽造技術の進歩で、暗号や方式の安全性が失われること。"},
        {"term": "メッセージ認証コード", "explanation": "共通鍵とメッセージから作る値。改ざんを検知できるが、否認防止はできない。"},
    ]
    d = {"lesson": {"id": "l-ct6", "title": "暗号とデジタル署名", "domain": "control", "estimatedMinutes": 18,
                    "summary": "共通鍵暗号・公開鍵暗号・ハイブリッド暗号の違い、ハッシュ関数とデジタル署名、鍵管理と危殆化、暗号化の使いどころとTLSを、部門の場面で判断できるように整理します。",
                    "sections": [{"heading": h, "body": b.strip()} for h, b in SECTIONS]},
         "questions": qs, "cards": {"id": "l-ct6", "units": UNITS}, "hints": hints, "glossary": gloss}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l-ct6.json')
    json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(qs), sum(len(b) for _, b in SECTIONS))
build()
