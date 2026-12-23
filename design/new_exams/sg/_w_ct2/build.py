import json, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sec import SECTIONS
from q1 import B
from q2 import Q
from q3 import D
from cards import CARDS, GLOSSARY

HINT_OVR = {
 "b-ct2-03": "入った人が『自分の認証』を使っているかどうかが分かれ目です。カードの受け渡しとは、誰が認証するかが違います。",
 "b-ct2-04": "扉が見るのは1枚のカードの『入』と『出』の並びです。物理的に人を止める設備とは、働く仕組みが違います。",
 "b-ct2-09": "ロックとの違いは、操作したあとに元へ戻せるかどうかです。中身そのものをどうするかを考えます。",
 "b-ct2-14": "数ある消去方法のうち、データ本体にも媒体にも手を加えない点がカギです。何を失わせると読めなくなるのかを考えます。",
 "b-ct2-15": "記録・見分け・同行のうち、欠けているものがある選択肢はどれかを探します。約束の有無は理由になるかを確かめます。",
 "b-ct2-05": "対象が机の上の物か画面かで区別します。ロックの話が出ていたら、もう1つの対策のことです。",
 "b-ct2-06": "机の上の物ではなく、パソコンの画面が対象です。無操作の時間に注目します。",
}
pos = [0, 1, 2, 3] * 10
random.Random(11).shuffle(pos)
qs, hints = [], {}
rows = []
for t in B: rows.append(t)
for t in Q: rows.append(t + (None,))
for t in D: rows.append(t + (None,))
assert len(rows) == 40
for i, t in enumerate(rows):
    qid, qu, cor, wr, ex, wx, svc, diff, tags, hint, bn = t
    p = pos[i]
    ch = list(wr); ch.insert(p, cor)
    wm = {}
    k = 0
    for j in range(4):
        if j == p: continue
        wm[str(j)] = wx[k]; k += 1
    qs.append({"id": qid, "question": qu, "choices": ch, "correctAnswers": [p], "explanation": ex,
               "wrongChoiceExplanations": wm, "domain": "control", "service": svc, "difficulty": diff,
               "tags": tags, "beginnerNote": bn if qid.startswith("b-") else None})
    hints[qid] = HINT_OVR.get(qid, hint)
out = {"lesson": {"id": "l-ct2", "title": "物理的管理策とモバイル機器", "domain": "control", "estimatedMinutes": 20,
        "summary": "物理的な境界とゾーニング、入退管理、クリアデスク、モバイル機器の紛失対策とMDM、可搬媒体の管理、データ消去を、部門の場面で学びます。",
        "sections": SECTIONS},
       "questions": qs, "cards": CARDS, "hints": hints, "glossary": GLOSSARY}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "l-ct2.json")
with open(p, "w", encoding="utf-8") as f: json.dump(out, f, ensure_ascii=False, indent=1)
print(sum(len(s["body"]) for s in SECTIONS), len(out["lesson"]["summary"]))
