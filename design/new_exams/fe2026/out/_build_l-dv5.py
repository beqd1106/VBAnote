# l-dv5 を _parts_l-dv5/ の部品から組み立てる
import json, os, sys, random
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '_parts_l-dv5')
sys.path.insert(0, P)
from sections import SECTIONS
from q_basic import Q_BASIC
from q_confirm import Q_CONFIRM
from q_drill import Q_DRILL
from hints import HINTS
from cards import UNITS

ALL = Q_BASIC + Q_CONFIRM + Q_DRILL
pos = [i % 4 for i in range(len(ALL))]
random.Random(5).shuffle(pos)
questions, hints = [], {}
for q, p in zip(ALL, pos):
    others = list(q['wrongs'])
    choices = [w[0] for w in others]
    choices.insert(p, q['correct'])
    wce = {}
    k = 0
    for i in range(4):
        if i == p: continue
        wce[str(i)] = others[k][1]; k += 1
    isb = q['id'].startswith('b-')
    questions.append({
        "id": q['id'], "question": q['q'], "choices": choices, "correctAnswers": [p],
        "explanation": q['exp'], "wrongChoiceExplanations": wce,
        "domain": "dev", "service": q['service'], "difficulty": q['diff'], "tags": q['tags'],
        "beginnerNote": q.get('note') if isb else None,
    })
    hints[q['id']] = q.get('hint') or HINTS[q['id']]

out = {
 "lesson": {"id": "l-dv5", "title": "クラウドネイティブとDevOps", "domain": "dev", "estimatedMinutes": 15,
  "summary": "コンテナと仮想マシンの違い、機能ごとに分けるマイクロサービス、サーバを意識しないサーバレスとFaaS、構成をコードにするIaC、環境を切り替えるブルーグリーンデプロイメントを、使い分けとともに学びます。",
  "sections": SECTIONS},
 "questions": questions,
 "cards": {"id": "l-dv5", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "コンテナ", "explanation": "アプリと必要な部品をまとめ、ホストOSのカーネルを共有して隔離された区画で動かす技術"},
  {"term": "マイクロサービスアーキテクチャ", "explanation": "機能ごとの小さなサービスに分け、APIで連携させてアプリを作る設計"},
  {"term": "サーバレス", "explanation": "サーバの用意や増減を事業者が担い、利用者が管理を意識しない考え方"},
  {"term": "FaaS", "explanation": "イベントをきっかけに、登録した関数を事業者の環境で実行する形態"},
  {"term": "IaC", "explanation": "インフラの構成を定義ファイルに書き、実行して環境を作る考え方"},
  {"term": "ブルーグリーンデプロイメント", "explanation": "同じ構成の環境を2つ用意し、振り分けを一度に切り替えるリリース方法"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-dv5.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
body = ''.join(s['body'] for s in SECTIONS)
print('書いた', len(questions), '問 本文', len(body), '字 正解位置', {i: pos.count(i) for i in range(4)})
