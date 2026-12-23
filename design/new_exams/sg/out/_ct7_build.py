# -*- coding: utf-8 -*-
import json, os, sys, random
D_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D_)
sys.stdout.reconfigure(encoding='utf-8')
from _ct7_sections import SECTIONS
from _ct7_qb import B
from _ct7_qq import Q
from _ct7_qd import D
from _ct7_cards import UNITS
from _ct7_add import ADD

# 正解の位置を0〜3に均等に散らす
rng = random.Random(7)
while True:
    pos = [i % 4 for i in range(40)]
    rng.shuffle(pos)
    if not any(len(set(pos[i:i+4])) == 1 for i in range(37)):
        break

questions, hints = [], {}
items = [('b', i, r) for i, r in enumerate(B, 1)] + [('q', i, r) for i, r in enumerate(Q, 1)] + [('d', i, r) for i, r in enumerate(D, 1)]
assert len(items) == 40
for n, (kind, i, r) in enumerate(items):
    text, correct, wrongs, expl, service, diff, tags, hint = r[:8]
    qid = f'{kind}-ct7-{i:02d}'
    p = pos[n]
    choices = [w[0] for w in wrongs]
    choices.insert(p, correct)
    reasons = [w[1] for w in wrongs]
    reasons.insert(p, None)
    questions.append({"id": qid, "question": text, "choices": choices, "correctAnswers": [p], "explanation": expl + ADD[f'{kind}-{i:02d}'],
        "wrongChoiceExplanations": {str(k): v for k, v in enumerate(reasons) if v}, "domain": "control",
        "service": service, "difficulty": diff, "tags": tags, "beginnerNote": r[8] if kind == 'b' else None})
    hints[qid] = hint

lesson = {"id": "l-ct7", "title": "安全な開発と脆弱性の評価", "domain": "control", "estimatedMinutes": 18,
    "summary": "ウェブの弱点への対策、IoT機器の管理、脆弱性の情報と診断、AIを使う守りとAIを守る対策を、部門のリーダーの判断とともに学びます。",
    "sections": [{"heading": h, "body": b.strip()} for h, b in SECTIONS]}
glossary = [
    {"term": "プレースホルダ", "explanation": "SQL文の形と入力値を分けて渡し、入力値を命令にさせない仕組み。"},
    {"term": "エスケープ", "explanation": "HTMLなどで特別な意味を持つ記号を、無害な表記に置き換える処理。"},
    {"term": "JC-STAR", "explanation": "IoT製品のセキュリティ要件への適合を評価し、ラベルで水準を示す制度。"},
    {"term": "CVSS", "explanation": "脆弱性の深刻度を0.0から10.0の数値で表す共通の評価の仕組み。"},
    {"term": "脆弱性診断", "explanation": "既知の脆弱性や設定の不備が残っていないかを幅広く調べる検査。"},
    {"term": "ペネトレーションテスト", "explanation": "攻撃者の立場で侵入を試み、到達できる範囲や被害を確かめる検査。"},
]
out = {"lesson": lesson, "questions": questions, "cards": {"id": "l-ct7", "units": UNITS}, "hints": hints, "glossary": glossary}
with open(os.path.join(D_, 'l-ct7.json'), 'w', encoding='utf-8', newline='\n') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# 点検用の数字
print('本文', sum(len(s['body']) for s in lesson['sections']), '節', len(lesson['sections']))
longest = [q['id'] for q in questions if len(q['choices'][q['correctAnswers'][0]]) == max(map(len, q['choices']))
           and sum(len(c) == max(map(len, q['choices'])) for c in q['choices']) == 1]
print('正解が単独で最長', len(longest), longest)
for q in questions:
    if not 80 <= len(q['explanation']) <= 220: print('解説の字数', q['id'], len(q['explanation']))
    if not 6 <= len(q['service']) <= 14: print('小分類の字数', q['id'], q['service'])
    if q['beginnerNote'] and len(q['beginnerNote']) > 40: print('一言が長い', q['id'])
for g in glossary:
    if len(g['explanation']) > 60: print('用語が長い', g['term'])
