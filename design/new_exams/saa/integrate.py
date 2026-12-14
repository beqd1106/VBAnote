# SAA-C03（out/<id>.json ＋ exam_entry.json ＋ terms.json ＋ services.json）を Resources と Web data に組み込む
#   python -I integrate.py          … 検査と件数の表示だけ
#   python -I integrate.py --write  … 書き込み（何度実行しても同じ結果）
import json, os, re, sys, subprocess
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..', '..'))
R = os.path.join(ROOT, 'Resources')
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
WRITE = '--write' in sys.argv
KEY = 'saa'
ORDER = ['l-sc1', 'l-sc2', 'l-sc3', 'l-sc4', 'l-sc5', 'l-sc6', 'l-sc7', 'l-rs1', 'l-rs2', 'l-rs3', 'l-rs4', 'l-rs5', 'l-rs6', 'l-rs7',
         'l-pf1', 'l-pf2', 'l-pf3', 'l-pf4', 'l-pf5', 'l-pf6', 'l-co1', 'l-co2', 'l-co3', 'l-co4', 'l-cs1']

def load(p): return json.load(open(p, encoding='utf-8'))
def dump(path, obj, compact=False):
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':')) if compact else json.dumps(obj, ensure_ascii=False, indent=1)
    open(path, 'wb').write((s + '\n').encode('utf-8'))
def dump_like(path, obj):
    raw = open(path, 'rb').read().decode('utf-8'); t = raw.replace('\r\n', '\n')
    if '\n' in t.strip():
        l2 = t.split('\n')[1]; out = json.dumps(obj, ensure_ascii=False, indent=len(l2) - len(l2.lstrip()))
    else:
        out = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    out += '\n' if t.endswith('\n') else ''
    if '\r\n' in raw: out = out.replace('\n', '\r\n')
    open(path, 'wb').write(out.encode('utf-8'))

LATER = {'l-sc6', 'l-sc7'}  # 追加予定（未執筆の間は飛ばす）
ORDER = [k for k in ORDER if k not in LATER or os.path.exists(os.path.join(D, 'out', k + '.json'))]
missing = [k for k in ORDER if not os.path.exists(os.path.join(D, 'out', k + '.json'))]
if missing: sys.exit(f'まだ無いレッスン: {missing}')
src = {k: load(os.path.join(D, 'out', k + '.json')) for k in ORDER}
L, Q, C, H, G = [], [], {}, {}, []
for k in ORDER:
    d = src[k]; ab = k[2:]; l = d['lesson']
    L.append({'id': k, 'title': l['title'], 'domain': l['domain'], 'estimatedMinutes': l['estimatedMinutes'], 'summary': l['summary'],
              'sections': l['sections'],
              'basicQuizIds': [f'b-{ab}-{i:02d}' for i in range(1, 16)], 'quizIds': [f'q-{ab}-{i:02d}' for i in range(1, 16)],
              'challengeQuizIds': [], 'drillQuizIds': [f'd-{ab}-{i:02d}' for i in range(1, 11)]})
    Q += d['questions']; C[k] = d['cards']; H.update(d['hints'])
    for g in d.get('glossary', []):
        if g['term'] not in {x['term'] for x in G}: G.append({'term': g['term'], 'explanation': g['explanation']})
T = load(os.path.join(D, 'terms.json')); S = load(os.path.join(D, 'services.json'))
E = load(os.path.join(R, 'exams.json'))
entry = load(os.path.join(D, 'exam_entry.json'))
entry['questionCount'] = len(Q); entry['lessonCount'] = len(L)
entry['keyTermIds'] = [t['id'] for t in T][:6]

# 検査
ids = [q['id'] for q in Q]
assert len(set(ids)) == len(ids), '問題IDの重複'
assert set(H) == set(ids), 'ヒントの抜け'
doms = {d['id'] for d in entry['domains']}
assert all(q['domain'] in doms for q in Q) and all(l['domain'] in doms for l in L), 'domain'
assert all(s['domain'] in doms for s in S) and all(t.get('id') for t in T)
bad = [q['id'] for q in Q if len(q['choices']) != 4 or len(q['correctAnswers']) != 1]
assert not bad, bad
print('レッスン', len(L), '問題', len(Q), 'ヒント', len(H), 'カード', len(C), '用語集', len(G), '用語', len(T), 'サービス', len(S))
print('領域別の問題数', {d: sum(q['domain'] == d for q in Q) for d in doms})
if not WRITE: sys.exit(0)

E = [x for x in E if x['key'] != KEY]
i = [x['key'] for x in E].index('az900' if any(x['key'] == 'az900' for x in E) else 'aws') + 1
E = E[:i] + [entry] + E[i:]
files = {'lessons': L, 'questions': Q, 'cards': C, 'hints': H, 'glossary': G, 'terms': T, 'services': S}
for n, obj in files.items():
    dump(os.path.join(R, f'{KEY}_{n}.json'), obj, compact=(n == 'cards'))
dump_like(os.path.join(R, 'exams.json'), E)

# 資格の一覧を持つ道具・テストに足す
def add_key(path, pattern, repl):
    s = open(path, encoding='utf-8').read()
    if f'"{KEY}"' in s: return
    s2 = re.sub(pattern, repl, s, count=1)
    assert s2 != s, path
    open(path, 'w', encoding='utf-8').write(s2)
add_key(os.path.join(ROOT, 'design', 'add_points.py'), r'"aws", ', '"aws", "saa", ')
add_key(os.path.join(ROOT, 'UITests', 'SmokeTests.swift'), r'"aws", ', '"aws", "saa", ')
subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'design', 'add_points.py'), '--apply'], check=True)

for n in files:
    p = os.path.join(R, f'{KEY}_{n}.json'); w = os.path.join(WEB, f'{KEY}_{n}.json')
    dump(w, load(p), compact=True)
dump_like(os.path.join(WEB, 'exams.json'), load(os.path.join(R, 'exams.json')))
print('書き込み済み（Resources・Web data・add_points・SmokeTests）')
subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'design', 'new_exams', 'sync_web_lessons.py')], check=True)
