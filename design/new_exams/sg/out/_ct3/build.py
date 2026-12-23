# -*- coding: utf-8 -*-
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sections import S
from qs import Q
from cards import CARDS_UNITS

PAT = [0, 2, 1, 3, 3, 1, 0, 2, 2, 3, 0, 1, 1, 0, 3, 2]
questions, hints = [], {}
for i, q in enumerate(Q):
    pos = PAT[i % 16]
    ch = list(q['w']); ew = list(q['ew'])
    ch.insert(pos, q['c'])
    wx = {}
    k = 0
    for j in range(4):
        if j == pos: continue
        wx[str(j)] = ew[k]; k += 1
    questions.append({
        "id": q['id'], "question": q['q'], "choices": ch, "correctAnswers": [pos],
        "explanation": q['e'], "wrongChoiceExplanations": wx,
        "domain": "control", "service": q['svc'], "difficulty": q['d'], "tags": q['tags'],
        "beginnerNote": q['bn'] if q['id'].startswith('b-') else None})
    hints[q['id']] = q['h']

out = {
 "lesson": {"id": "l-ct3", "title": "アクセス管理と認証", "domain": "control", "estimatedMinutes": 18,
   "summary": "最小特権、IDとアクセス権の付与・見直し・削除、パスワード、多要素認証と多段階認証の違い、SSO、生体認証、パスキー、eKYC、3Dセキュアを部門の場面で整理します。",
   "sections": [{"heading": h, "body": b} for h, b in S]},
 "questions": questions,
 "cards": {"id": "l-ct3", "units": CARDS_UNITS},
 "hints": hints,
 "glossary": [
  {"term": "最小特権", "explanation": "業務に必要な最小限の権限だけを利用者に与えるという、アクセス権付与の基本原則。"},
  {"term": "多要素認証", "explanation": "知識・所持・生体のうち、異なる種類の要素を2つ以上組み合わせて本人を確かめる認証。"},
  {"term": "多段階認証", "explanation": "認証を複数回に分けて行う方式。各段階の要素の種類は問わない。"},
  {"term": "リスクベース認証", "explanation": "ログインの状況から危険度を判定し、高いときだけ追加の認証を求める方式。"},
  {"term": "パスキー", "explanation": "FIDOの仕組みに基づく認証情報。公開鍵だけをサーバに登録し、パスワードを使わずにログインする。"},
  {"term": "本人拒否率・他人受入率", "explanation": "生体認証の誤りの指標。本人を誤って拒否する割合と、他人を誤って受け入れる割合。"}]
}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l-ct3.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('written', sum(len(b) for h, b in S))
