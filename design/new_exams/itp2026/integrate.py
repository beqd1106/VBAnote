# ITパスポートの追加（out/<id>.json の新レッスン＋drill_out/<id>.json の追加ドリル）を Resources と Web data に組み込む
#   python -I integrate.py          … 検査と件数の表示だけ
#   python -I integrate.py --write  … 書き込み（base/ に取った元データから毎回作り直すので、何度実行しても同じ結果）
import json, os, re, sys, shutil, subprocess
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..', '..'))
R = os.path.join(ROOT, 'Resources')
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
WRITE = '--write' in sys.argv
NAMES = ['lessons', 'questions', 'cards', 'hints', 'glossary']
NEW = ['l-sc4', 'l-sc5', 'l-sc6', 'l-sc7', 'l-sc8', 'l-sb4', 'l-sb5', 'l-sb6', 'l-sb7', 'l-sb8', 'l-ss4', 'l-md4', 'l-sv4', 'l-tb4', 'l-tb5', 'l-tb6', 'l-cs4', 'l-cs5', 'l-te4', 'l-te5', 'l-te6', 'l-te8']
ONLY = [a for a in sys.argv[1:] if a.startswith('l-')]  # 指定があればそのレッスンだけ足す（途中の確認用）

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

# 元データ（追加前）を base/ に一度だけ取る
B = os.path.join(D, 'base'); os.makedirs(B, exist_ok=True)
for n in NAMES:
    if not os.path.exists(os.path.join(B, f'itp_{n}.json')):
        shutil.copy(os.path.join(R, f'itp_{n}.json'), os.path.join(B, f'itp_{n}.json'))
L, Q, C, H, G = (load(os.path.join(B, f'itp_{n}.json')) for n in NAMES)
byid = {l['id']: l for l in L}

# 1. 既存レッスンの追加ドリル
nd = 0
for lid, l in byid.items():
    p = os.path.join(D, 'drill_out', lid + '.json')
    if not os.path.exists(p) or (ONLY and lid not in ONLY): continue
    if not os.path.exists(os.path.join(D, 'drill_judge', lid + '.md')): continue  # 採点まで済んだものだけ
    d = load(p); qs = d['questions']
    Q += qs; H.update(d['hints']); l['drillQuizIds'] = (l.get('drillQuizIds') or []) + [q['id'] for q in qs]; nd += len(qs)

# 2. 新しいレッスン（同じ領域の既存レッスンの後ろに入れる）
added = []
for k in NEW:
    p = os.path.join(D, 'out', k + '.json')
    if not os.path.exists(p) or (ONLY and k not in ONLY): continue
    if not os.path.exists(os.path.join(D, 'judge', k + '_final.md')) and not ONLY: continue  # 最終確認まで済んだものだけ
    d = load(p); ab = k[2:]; l = d['lesson']
    new = {'id': k, 'title': l['title'], 'domain': l['domain'], 'estimatedMinutes': l['estimatedMinutes'], 'summary': l['summary'],
           'sections': l['sections'],
           'basicQuizIds': [f'b-{ab}-{i:02d}' for i in range(1, 16)], 'quizIds': [f'q-{ab}-{i:02d}' for i in range(1, 16)],
           'challengeQuizIds': None, 'drillQuizIds': [f'd-{ab}-{i:02d}' for i in range(1, 11)]}
    last = max(i for i, x in enumerate(L) if x['domain'] == l['domain'])
    L.insert(last + 1, new)
    Q += d['questions']; C[k] = d['cards']; H.update(d['hints'])
    for g in d.get('glossary', []):
        if g['term'] not in {x['term'] for x in G}: G.append({'term': g['term'], 'explanation': g['explanation']})
    # 新しいレッスンの追加ドリル（drill_out/<id>.json があれば足して20問に）
    dp = os.path.join(D, 'drill_out', k + '.json')
    if os.path.exists(dp) and os.path.exists(os.path.join(D, 'drill_judge', k + '.md')):
        dd = load(dp); Q += dd['questions']; H.update(dd['hints']); new['drillQuizIds'] += [q['id'] for q in dd['questions']]; nd += len(dd['questions'])
    added.append(k)

# 検査
ids = [q['id'] for q in Q]
assert len(set(ids)) == len(ids), '問題IDの重複'
assert set(H) == set(ids), f'ヒントの抜け/余分: {sorted(set(ids) ^ set(H))[:5]}'
qset = set(ids)
for l in L:
    for f in ('basicQuizIds', 'quizIds', 'drillQuizIds'):
        miss = [x for x in (l.get(f) or []) if x not in qset]
        assert not miss, (l['id'], f, miss[:3])
bad = [q['id'] for q in Q if len(q['choices']) != 4 or len(q['correctAnswers']) != 1]
assert not bad, bad
print('追加レッスン', added, '追加ドリル', nd)
print('レッスン', len(L), '問題', len(Q), 'ヒント', len(H), 'カード', len(C), '用語集', len(G))
print('ランダム問題の数', {l['id']: len(l.get('drillQuizIds') or []) for l in L})
if not WRITE: sys.exit(0)

files = {'lessons': L, 'questions': Q, 'cards': C, 'hints': H, 'glossary': G}
for n, obj in files.items():
    dump_like(os.path.join(R, f'itp_{n}.json'), obj)
    dump_like(os.path.join(WEB, f'itp_{n}.json'), obj)
for p in (os.path.join(R, 'exams.json'), os.path.join(WEB, 'exams.json')):
    E = load(p)
    for x in E:
        if x['key'] == 'itp': x['questionCount'] = len(Q); x['lessonCount'] = len(L)
    dump_like(p, E)
subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'design', 'add_points.py'), '--apply'], check=True)
subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'design', 'new_exams', 'sync_web_lessons.py')], check=True)
print('書き込み済み（Resources・Web data・出題ポイント）')
