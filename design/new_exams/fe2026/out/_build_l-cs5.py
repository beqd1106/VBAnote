# l-cs5 を部品（_parts_l-cs5/）から組み立てて out/l-cs5.json に書く
import json, os, sys, collections
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-cs5'))
from sections import SECTIONS
from questions_b import QB
from questions_q import QQ
from questions_d import QD
from cards import UNITS

DOM = 'computer'
# 節：スケジューリングの2節を1つにまとめて7節にする
secs = list(SECTIONS)
secs[3] = {"heading": "CPUの割当て：ノンプリエンプティブ方式とタイムクウォンタム",
           "body": secs[3]["body"] + "\n" + secs[4]["body"]}
del secs[4]

allq = QB + QQ + QD
# 正解位置：固定のものを先に数え、残りは少ない位置へ順に置く
cnt = collections.Counter(q['ans'] for q in allq if 'fc' in q)
qs, hints = [], {}
for i, q in enumerate(allq):
    if 'fc' in q:
        ch, ans = q['fc'], q['ans']
        wce = {str(k): v for k, v in q['fw'].items()}
    else:
        order = [(i + k) % 4 for k in range(4)]
        ans = min(order, key=lambda p: cnt[p])
        cnt[ans] += 1
        ch = [None] * 4; wce = {}
        rest = [p for p in range(4) if p != ans]
        ch[ans] = q['c']
        for p, (t, why) in zip(rest, q['w']):
            ch[p] = t; wce[str(p)] = why
    kind = q['id'][0]
    diff = {'b': 1 if i % 3 else 2, 'q': 2 if i % 2 else 3, 'd': 3}[kind]
    qs.append({"id": q['id'], "question": q['q'], "choices": ch, "correctAnswers": [ans],
               "explanation": q['e'], "wrongChoiceExplanations": dict(sorted(wce.items())),
               "domain": DOM, "service": q['svc'], "difficulty": diff, "tags": q['tags'],
               "beginnerNote": q.get('n') if kind == 'b' else None})
    hints[q['id']] = q['h']

out = {
 "lesson": {"id": "l-cs5", "title": "OSの内部構造と起動・記憶管理", "domain": DOM, "estimatedMinutes": 18,
            "summary": "カーネルの2つの構成とCPUの動作モード、OSの起動の流れ、CPUを取り上げない方式と持ち時間、主記憶の退避・復帰と空きのまとめ方、動的アドレス変換を、計算と紛らわしい言葉の区別まで学びます。",
            "sections": secs},
 "questions": qs,
 "cards": {"id": "l-cs5", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "マイクロカーネル", "explanation": "カーネルを最小限にし、ファイル管理やドライバを外のプロセスで動かす構成"},
  {"term": "カーネルモード", "explanation": "特権命令を実行できるCPUの動作モード。OSのカーネルが動く"},
  {"term": "ブートストラップ", "explanation": "小さなプログラムが次のプログラムを順に読み込んで起動する仕組み"},
  {"term": "タイムクウォンタム", "explanation": "ラウンドロビンで1回の割当てにCPUを使える時間の上限"},
  {"term": "コンパクション", "explanation": "使用中の領域を移動し、散らばった空きを一つにまとめる操作"},
  {"term": "動的アドレス変換", "explanation": "実行中に仮想アドレスを実アドレスへその都度変換する仕組み"},
 ],
}
p = os.path.join(D, 'l-cs5.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('written', p, dict(sorted(collections.Counter(q['correctAnswers'][0] for q in qs).items())),
      'body', sum(len(s['body']) for s in secs))
