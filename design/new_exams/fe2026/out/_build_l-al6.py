# l-al6 を部品（_parts_l-al6/）から組み立てて out/l-al6.json に書く
import json, os, random, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-al6'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS

DOM = 'algoB'
AB = 'al6'
assert len(QB) == 15 and len(QQ) == 15 and len(QD) == 10
pos = [0] * 10 + [1] * 10 + [2] * 10 + [3] * 10
random.Random(606).shuffle(pos)

questions, hints = [], {}
k = 0
for pre, arr, diff in (('b', QB, 1), ('q', QQ, 2), ('d', QD, 3)):
    for i, x in enumerate(arr, 1):
        qid = f'{pre}-{AB}-{i:02d}'
        p = pos[k]; k += 1
        choices = list(x['ng']); whys = list(x['why'])
        assert len(choices) == 3 and len(whys) == 3, qid
        choices.insert(p, x['ok'])
        wce, j = {}, 0
        for c in range(4):
            if c == p: continue
            wce[str(c)] = whys[j]; j += 1
        d = x.get('diff', diff)
        if pre == 'b' and i in (1, 2, 7, 8, 13, 14): d = 2
        if pre == 'q' and i in (1, 2, 4, 8, 11, 15): d = 3
        questions.append({
            'id': qid, 'question': x['q'], 'choices': choices, 'correctAnswers': [p],
            'explanation': x['ex'], 'wrongChoiceExplanations': wce,
            'domain': DOM, 'service': x['sv'], 'difficulty': d, 'tags': x['tags'],
            'beginnerNote': x.get('note') if pre == 'b' else None,
        })
        hints[qid] = x['hint']

out = {
    'lesson': {
        'id': 'l-al6', 'title': '科目B 情報セキュリティの演習', 'domain': DOM, 'estimatedMinutes': 20,
        'summary': '会社の事例を資産・脅威・弱点・既存の対策の表に整理し、段階や暫定か恒久かの物差しで対策を絞る手順を学び、Web・ログイン・接続認証・送金・ランサムウェア・クラウドなどの場面別に対策の選び方を練習します。',
        'sections': SECTIONS,
    },
    'questions': questions,
    'cards': {'id': 'l-al6', 'units': UNITS},
    'hints': hints,
    'glossary': [
        {'term': '脅威と弱点', 'explanation': '脅威は資産を損なう外からの原因、弱点は脅威がつけ込む自社の側の欠けた状態'},
        {'term': '暫定対策と恒久対策', 'explanation': '改修までの間に打つつなぎの対策と、弱点の原因そのものを取り除く対策'},
        {'term': 'リスク受容', 'explanation': '被害が小さく費用が見合わないとき、対策をとらずに受け入れ、状況を監視すること'},
        {'term': '不正のトライアングル', 'explanation': '機会・動機・正当化がそろうと不正が起こりやすいという考え方。仕組みで減らすのは機会'},
        {'term': 'トランザクション認証', 'explanation': '取引内容をPCとは別の機器に表示させ、利用者が確かめてから確定する方式'},
    ],
}
p = os.path.join(D, 'l-al6.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
from collections import Counter
print('wrote', p, Counter(q['correctAnswers'][0] for q in questions))
