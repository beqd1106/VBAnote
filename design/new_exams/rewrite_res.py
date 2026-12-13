# Resources にしかない資格（itp・aip・dify など）の薄い解説・×の理由を書き直す（2026-12-14）
#   python -I rewrite_res.py itp list    … _rewrite_res/itp/in_<lesson>.json（REWRITE_THIN.md と同じ形）
#   python -I rewrite_res.py itp apply   … out_<lesson>.json を Resources と Web data に取り込む
# 対象：×の理由が無い・15字未満の×がある・解説が60字未満。×の理由が無い問題は、全誤答のキーを空文字で渡す。
import json, glob, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(D, '..', '..'))
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
ex, mode = sys.argv[1], sys.argv[2]
RW = os.path.join(D, '_rewrite_res', ex); os.makedirs(RW, exist_ok=True)
qp = os.path.join(ROOT, 'Resources', f'{ex}_questions.json')
Q = json.load(open(qp, encoding='utf-8')); L = json.load(open(os.path.join(ROOT, 'Resources', f'{ex}_lessons.json'), encoding='utf-8'))
by = {}
for l in L:
    for f in ('basicQuizIds', 'quizIds', 'drillQuizIds', 'challengeQuizIds'):
        for i in (l.get(f) or []): by.setdefault(i, l['id'])
if mode == 'list':
    work = {}
    for q in Q:
        w = q.get('wrongChoiceExplanations') or {}
        wrong = [str(i) for i in range(len(q['choices'])) if i not in q['correctAnswers']]
        if not w or any(len(v) < 15 for v in w.values()) or len(q['explanation']) < 60:
            work.setdefault(by.get(q['id'], 'none'), []).append({'id': q['id'], 'question': q['question'], 'choices': q['choices'],
                'correctAnswers': q['correctAnswers'], 'explanation': q['explanation'], 'wrongChoiceExplanations': {k: w.get(k, '') for k in wrong}})
    les = {l['id']: l for l in L}
    for lid, qs in work.items():
        l = les.get(lid, {'title': '', 'sections': []})
        body = '\n'.join(s.get('heading', '') + '\n' + s.get('body', '') for s in l.get('sections', []))
        json.dump({'lesson': lid, 'title': l.get('title', ''), 'body': body, 'repeated': [], 'questions': qs},
                  open(os.path.join(RW, f'in_{lid}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in work.items()}); print('対象の問題', sum(map(len, work.values())))
else:
    patch = {}
    for p in glob.glob(os.path.join(RW, 'out_*.json')): patch.update(json.load(open(p, encoding='utf-8')))
    n = 0
    for q in Q:
        v = patch.get(q['id'])
        if not v: continue
        if len(v.get('explanation', '')) >= 50: q['explanation'] = v['explanation']
        wrong = {str(i) for i in range(len(q['choices'])) if i not in q['correctAnswers']}
        w = {k: t for k, t in (v.get('wrongChoiceExplanations') or {}).items() if k in wrong and t}
        if w: q['wrongChoiceExplanations'] = {**(q.get('wrongChoiceExplanations') or {}), **w}
        n += 1
    def dump_like(path, obj):
        raw = open(path, 'rb').read().decode('utf-8'); t = raw.replace('\r\n', '\n')
        if '\n' in t.strip():
            l2 = t.split('\n')[1]; out = json.dumps(obj, ensure_ascii=False, indent=len(l2) - len(l2.lstrip()))
        else:
            out = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
        out += '\n' if t.endswith('\n') else ''
        if '\r\n' in raw: out = out.replace('\n', '\r\n')
        open(path, 'wb').write(out.encode('utf-8'))
    dump_like(qp, Q); dump_like(os.path.join(WEB, f'{ex}_questions.json'), Q)
    print('取り込んだ問題', n)
