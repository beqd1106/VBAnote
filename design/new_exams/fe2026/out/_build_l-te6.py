# l-te6 を部品（_parts_l-te6/）から組み立てて out/l-te6.json に書く
import json, os, random, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-te6'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS

DOM = 'techElem'
pos = [0] * 10 + [1] * 10 + [2] * 10 + [3] * 10
random.Random(6).shuffle(pos)

questions, hints = [], {}
groups = [('b', QB, 1), ('q', QQ, 2), ('d', QD, 3)]
k = 0
for pre, arr, diff in groups:
    for i, x in enumerate(arr, 1):
        qid = f'{pre}-te6-{i:02d}'
        p = pos[k]; k += 1
        choices = list(x['ng']); whys = list(x['why'])
        choices.insert(p, x['ok'])
        wce = {}
        j = 0
        for c in range(4):
            if c == p: continue
            wce[str(c)] = whys[j]; j += 1
        d = 2 if pre == 'b' and i in (8, 9) else diff
        if pre == 'q' and i in (6, 11, 12): d = 3
        questions.append({
            'id': qid, 'question': x['q'], 'choices': choices, 'correctAnswers': [p],
            'explanation': x['ex'], 'wrongChoiceExplanations': wce,
            'domain': DOM, 'service': x['sv'], 'difficulty': d, 'tags': x['tags'],
            'beginnerNote': x.get('note') if pre == 'b' else None,
        })
        hints[qid] = x['hint']

out = {
    'lesson': {
        'id': 'l-te6', 'title': '入力検査と画面・メディア表現', 'domain': DOM, 'estimatedMinutes': 15,
        'summary': '入力の誤りを見つける各種チェックとチェックキャラクター、桁別コード・表意コードの設計、プログレッシブエンハンスメントとWCAG、MIDI・WAV・Exif・H.264・HEVCの特徴を区別します。',
        'sections': SECTIONS,
    },
    'questions': questions,
    'cards': {'id': 'l-te6', 'units': UNITS},
    'hints': hints,
    'glossary': [
        {'term': '照合チェック', 'explanation': '入力したコードがマスタファイルに登録されているかを突き合わせて確かめる入力チェック'},
        {'term': 'バランスチェック', 'explanation': '借方と貸方の合計のように、本来等しくなる2つの値が一致するかを確かめる入力チェック'},
        {'term': 'チェックキャラクター', 'explanation': 'コード本体から計算した検査用の文字。入力時に再計算して一致を確かめ、打ち間違いを見つける'},
        {'term': '桁別コード', 'explanation': '桁の位置ごとに分類の意味を持たせたコード。分類ごとの集計がしやすい'},
        {'term': 'プログレッシブエンハンスメント', 'explanation': '基本の内容を全環境向けに作り、高機能な環境に機能を段階的に足すWebの作り方'},
        {'term': 'HEVC', 'explanation': 'H.264の後継の動画圧縮符号化方式（H.265）。同じ画質をより小さいデータ量で記録できる'},
    ],
}
p = os.path.join(D, 'l-te6.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('written', p, 'body', sum(len(s['body']) for s in SECTIONS), 'pos', {i: pos.count(i) for i in range(4)})
