# FE 追加レッスン（out/<id>.json）を Resources と Web data に組み込む
#   python -I integrate.py          … 何が変わるかだけ表示
#   python -I integrate.py --write  … 書き込み（何度実行しても同じ結果）
import json, os, sys, subprocess
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, '..', '..', 'Resources')
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
WRITE = '--write' in sys.argv
AFTER = {'l-th3': ['l-th4', 'l-th5', 'l-th6'], 'l-te3': ['l-te4', 'l-te5'], 'l-se3': ['l-se4'],
         'l-st3': ['l-st4'], 'l-al2': ['l-al4']}
NEW = [k for v in AFTER.values() for k in v]
EX = 'fe'

def load(p): return json.load(open(p, encoding='utf-8'))
def dump_like(path, obj):
    raw = open(path, 'rb').read().decode('utf-8'); t = raw.replace('\r\n', '\n')
    if '\n' in t.strip():
        l2 = t.split('\n')[1]; out = json.dumps(obj, ensure_ascii=False, indent=len(l2) - len(l2.lstrip()))
    else:
        out = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    out += '\n' if t.endswith('\n') else ''
    if '\r\n' in raw: out = out.replace('\n', '\r\n')
    open(path, 'wb').write(out.encode('utf-8'))

src = {k: load(os.path.join(D, 'out', k + '.json')) for k in NEW}
L = [l for l in load(os.path.join(R, EX + '_lessons.json')) if l['id'] not in NEW]
Q = load(os.path.join(R, EX + '_questions.json'))
C = load(os.path.join(R, EX + '_cards.json'))
H = load(os.path.join(R, EX + '_hints.json'))
G = load(os.path.join(R, EX + '_glossary.json'))
E = load(os.path.join(R, 'exams.json'))

new_ids = set()
def lesson_of(k):
    d = src[k]; ab = k[2:]; l = dict(d['lesson'])
    l = {kk: l[kk] for kk in ['id', 'title', 'domain', 'estimatedMinutes', 'summary', 'sections']}
    l['basicQuizIds'] = [f'b-{ab}-{i:02d}' for i in range(1, 16)]
    l['quizIds'] = [f'q-{ab}-{i:02d}' for i in range(1, 16)]
    l['challengeQuizIds'] = []
    l['drillQuizIds'] = [f'd-{ab}-{i:02d}' for i in range(1, 11)]
    return l

for prev, ks in AFTER.items():
    i = [x['id'] for x in L].index(prev) + 1
    L = L[:i] + [lesson_of(k) for k in ks] + L[i:]
for k in NEW:
    for q in src[k]['questions']: new_ids.add(q['id'])
Q = [q for q in Q if q['id'] not in new_ids]
for k in NEW:
    Q += src[k]['questions']
    C[k] = src[k]['cards']
    for qid, h in src[k]['hints'].items(): H[qid] = h
terms = {g['term'] for g in G}
for k in NEW:
    for g in src[k].get('glossary', []):
        if g['term'] not in terms: G.append({'term': g['term'], 'explanation': g['explanation']}); terms.add(g['term'])

assert len({q['id'] for q in Q}) == len(Q), '問題IDの重複'
for l in L:
    for f in ('basicQuizIds', 'quizIds', 'drillQuizIds'):
        for x in l[f]: assert any(q['id'] == x for q in Q), (l['id'], x)

for e in E:
    if e['key'] != EX: continue
    e['questionCount'] = len(Q); e['lessonCount'] = len(L)
    add = {1: '／AI・機械学習／統計と文字コード／グラフ探索・ダイクストラ法', 3: '／XML・JSON・Web API・NoSQL／LAN機器・無線LAN・VLAN',
           4: '／送信ドメイン認証・ゼロトラスト・SBOM', 6: '／中小受託取引適正化法・KPI・RTO/RPO', 7: '／木・グラフ・再帰のトレースとデバッグ'}
    for w in e['roadmap']:
        x = add.get(w['week'])
        if x and x not in w['detail']: w['detail'] += x
print('レッスン', len(L), '問題', len(Q), 'ヒント', len(H), 'カード', len(C), '用語', len(G))
if not WRITE: sys.exit(0)
for name, obj in [(EX + '_lessons', L), (EX + '_questions', Q), (EX + '_cards', C), (EX + '_hints', H), (EX + '_glossary', G), ('exams', E)]:
    dump_like(os.path.join(R, name + '.json'), obj)
subprocess.run([sys.executable, '-I', os.path.join(D, '..', 'add_points.py'), '--apply'], check=True)
for name in [EX + '_lessons', EX + '_questions', EX + '_cards', EX + '_hints', EX + '_glossary', 'exams']:
    dump_like(os.path.join(WEB, name + '.json'), load(os.path.join(R, name + '.json')))
print('書き込み済み（Resources・Web data）')
subprocess.run([sys.executable, '-I', os.path.join(D, '..', 'new_exams', 'sync_web_lessons.py')], check=True)
