# l-se6 を部品（_parts_l-se6/）から組み立てて out/l-se6.json に書く
import json, os, random, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-se6'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS

DOM = 'security'
AB = 'se6'
assert len(QB) == 15 and len(QQ) == 15 and len(QD) == 10
pos = [0] * 10 + [1] * 10 + [2] * 10 + [3] * 10
random.Random(66).shuffle(pos)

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
        if pre == 'b' and i in (5, 7, 8): d = 2
        if pre == 'q' and i in (4, 6, 14, 15): d = 3
        questions.append({
            'id': qid, 'question': x['q'], 'choices': choices, 'correctAnswers': [p],
            'explanation': x['ex'], 'wrongChoiceExplanations': wce,
            'domain': DOM, 'service': x['sv'], 'difficulty': d, 'tags': x['tags'],
            'beginnerNote': x.get('note') if pre == 'b' else None,
        })
        hints[qid] = x['hint']

out = {
    'lesson': {
        'id': 'l-se6', 'title': '認証連携と管理策', 'domain': DOM, 'estimatedMinutes': 15,
        'summary': 'OAuth 2.0・OpenID Connect・SAMLによる認可と認証連携、FIDOとパスキー、EAP-TLS・PEAP・認証VLANによる接続認証、SIEMとSOAR、許可リストと拒否リスト、責任共有モデルやデータマスキングなどの管理策を区別します。',
        'sections': SECTIONS,
    },
    'questions': questions,
    'cards': {'id': 'l-se6', 'units': UNITS},
    'hints': hints,
    'glossary': [
        {'term': 'OAuth 2.0', 'explanation': '利用者の資源へのアクセスを、パスワードを渡さずにトークンで別のアプリへ限定して委任する枠組み'},
        {'term': 'OpenID Connect', 'explanation': 'OAuth 2.0を土台に、署名付きのIDトークンで利用者が誰かを伝える認証連携の規格'},
        {'term': 'SAML', 'explanation': 'XMLのアサーションでIdPからSPへ認証結果や属性を伝える認証連携の規格'},
        {'term': 'FIDO', 'explanation': '端末で作った鍵の組を使い、サーバには公開鍵だけを登録するパスワードレス認証の標準仕様'},
        {'term': 'SIEM', 'explanation': '多くの機器のログを集めて相関分析し、脅威の兆候を見つけて通知する仕組み'},
        {'term': '責任共有モデル', 'explanation': 'クラウドのセキュリティの責任を、事業者と利用者で範囲を分けて受け持つ考え方'},
    ],
}
p = os.path.join(D, 'l-se6.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('wrote', p, len(questions), 'questions', sum(len(s['body']) for s in SECTIONS), 'chars')
