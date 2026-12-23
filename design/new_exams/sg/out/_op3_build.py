import json, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _op3_text import SECTIONS
from _op3_qb import B
from _op3_qq import Q
from _op3_qd import D
from _op3_ovr import OVR
from _op3_cards import CARDS, HINTS, GLOSSARY

rng = random.Random(20261224)
pos = []
for _ in range(10):
    blk = [0, 1, 2, 3]; rng.shuffle(blk); pos += blk
out = []
def add(items, prefix, diffs):
    for i, it in enumerate(items, 1):
        p = pos[len(out)]
        o = OVR.get(f"{prefix}{i:02d}")
        if o:
            it = dict(it); it['w'] = o[1]
            if o[0]: it['c'] = o[0]
        ch = list(it['w']); ch.insert(p, it['c'])
        wx = list(it['x']);
        wrong_idx = [k for k in range(4) if k != p]
        wce = {str(k): wx[j] for j, k in enumerate(wrong_idx)}
        out.append({"id": f"{prefix}-op3-{i:02d}", "question": it['q'], "choices": ch, "correctAnswers": [p],
                    "explanation": it['e'], "wrongChoiceExplanations": wce, "domain": it['d'], "service": it['s'],
                    "difficulty": diffs[(i - 1) % len(diffs)] if prefix != 'b' else (1 if i <= 8 else 2),
                    "tags": it['t'], "beginnerNote": it.get('n') if prefix == 'b' else None})
add(B, 'b', [1]); add(Q, 'q', [2, 3]); add(D, 'd', [3])
assert len(out) == 40
d = {"lesson": {"id": "l-op3", "title": "ケース：外部委託・クラウド・生成AI の利用", "domain": "mgmt", "estimatedMinutes": 25,
        "summary": "委託先の事前調査・契約・委託中の確認・終了時の消去と、クラウドや生成 AI の利用の可否を、部門のリーダーの立場で判断する場面を学びます。",
        "sections": [{"heading": h, "body": b} for h, b in SECTIONS]},
     "questions": out, "cards": CARDS, "hints": HINTS, "glossary": GLOSSARY}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l-op3.json')
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(len(b) for _, b in SECTIONS))
