# PMOS 新レッスン（out/<id>.json）を Resources と Web data に組み込む
#   python -I integrate.py          … 何が変わるかだけ表示
#   python -I integrate.py --write  … 書き込み（何度実行しても同じ結果）
import json, os, sys, subprocess
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, '..', '..', 'Resources')
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
WRITE = '--write' in sys.argv
NEW_AFTER_PO3 = ['l-pr1', 'l-ps1', 'l-ps2', 'l-ps3', 'l-ps4']
NEW_AT_END = ['l-cs1']
NEW = NEW_AFTER_PO3 + NEW_AT_END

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
L = [l for l in load(os.path.join(R, 'pmos_lessons.json')) if l['id'] not in NEW]
Q = load(os.path.join(R, 'pmos_questions.json'))
C = load(os.path.join(R, 'pmos_cards.json'))
H = load(os.path.join(R, 'pmos_hints.json'))
G = load(os.path.join(R, 'pmos_glossary.json'))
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

i = [x['id'] for x in L].index('l-po3') + 1
L = L[:i] + [lesson_of(k) for k in NEW_AFTER_PO3] + L[i:] + [lesson_of(k) for k in NEW_AT_END]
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
    if e['key'] != 'pmos': continue
    e['questionCount'] = len(Q); e['lessonCount'] = len(L)
    for w in e['roadmap']:
        if w['week'] == 1 and '役割と職種' not in w['detail']:
            w['detail'] += '／PMOの役割と職種、導入のメリットと限界'
        if w['week'] == 2 and '課題の見つけ方' not in w['detail']:
            w['detail'] += '／導入の工程（課題の見つけ方・目標と指標・支援内容と位置づけ・立ち上げ）'
        if w['week'] == 8 and 'ケース演習' not in w['detail']:
            w['detail'] = 'ケース演習で総まとめ／' + w['detail']

print('レッスン', len(L), '問題', len(Q), 'ヒント', len(H), 'カード', len(C), '用語', len(G))
if not WRITE: sys.exit(0)
for name, obj in [('pmos_lessons', L), ('pmos_questions', Q), ('pmos_cards', C), ('pmos_hints', H), ('pmos_glossary', G), ('exams', E)]:
    dump_like(os.path.join(R, name + '.json'), obj)
subprocess.run([sys.executable, '-I', os.path.join(D, '..', 'add_points.py'), '--apply'], check=True)
for name in ['pmos_lessons', 'pmos_questions', 'pmos_cards', 'pmos_hints', 'pmos_glossary', 'exams']:
    dump_like(os.path.join(WEB, name + '.json'), load(os.path.join(R, name + '.json')))
print('書き込み済み（Resources・Web data）')
