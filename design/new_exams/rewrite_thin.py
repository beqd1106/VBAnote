# 中身の薄い解説・×の理由（定型文が残っている／短すぎる）を書き直すための作業票を作り、書き直しを取り込む（2026-12-14）
#   python -I rewrite_thin.py saa list    … <exam>/_rewrite/in_<lesson>.json を作る（対象の問題だけ）
#   python -I rewrite_thin.py saa apply   … <exam>/_rewrite/out_<lesson>.json を out/<lesson>.json に取り込む
# out_<lesson>.json の形： {"<問題ID>": {"explanation": "...", "wrongChoiceExplanations": {"0": "...", ...}}, ...}
#   （書き直さなかった項目は省いてよい。正解・選択肢は変えない）
import json, glob, os, re, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
ex, mode = sys.argv[1], sys.argv[2]
OUT = os.path.join(D, ex, 'out'); RW = os.path.join(D, ex, '_rewrite')
os.makedirs(RW, exist_ok=True)

def sents(t): return [x.strip() for x in re.split(r'(?<=。)', t) if x.strip()]

if mode == 'list':
    tot = 0
    for p in sorted(glob.glob(os.path.join(OUT, 'l-*.json'))):
        lid = os.path.basename(p)[:-5]; d = json.load(open(p, encoding='utf-8')); Q = d['questions']
        cnt = collections.Counter()
        for q in Q:
            seen = set()
            for t in list(q['wrongChoiceExplanations'].values()) + [q['explanation']]:
                for x in sents(t):
                    if len(x) >= 12 and x not in seen: seen.add(x); cnt[x] += 1
        rep = {x for x, n in cnt.items() if n >= 3}
        work = []
        for q in Q:
            w = q['wrongChoiceExplanations']
            thin = (len(q['explanation']) < 60 or any(x in rep for x in sents(q['explanation']))
                    or any(len(v) < 15 or any(x in rep for x in sents(v)) for v in w.values()))
            if thin:
                work.append({'id': q['id'], 'question': q['question'], 'choices': q['choices'], 'correctAnswers': q['correctAnswers'],
                             'explanation': q['explanation'], 'wrongChoiceExplanations': w})
        body = '\n'.join(s.get('heading', s.get('title', '')) + '\n' + s['body'] for s in d['lesson']['sections'])
        if work:
            json.dump({'lesson': lid, 'title': d['lesson']['title'], 'body': body, 'repeated': sorted(rep), 'questions': work},
                      open(os.path.join(RW, f'in_{lid}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            tot += len(work); print(lid, len(work))
    print('対象の問題', tot)
else:
    n = 0; bad = []
    for p in sorted(glob.glob(os.path.join(RW, 'out_l-*.json'))):
        lid = os.path.basename(p)[4:-5]; patch = json.load(open(p, encoding='utf-8'))
        op = os.path.join(OUT, lid + '.json'); d = json.load(open(op, encoding='utf-8'))
        by = {q['id']: q for q in d['questions']}
        for qid, v in patch.items():
            q = by.get(qid)
            if not q: bad.append((lid, qid, 'IDがない')); continue
            if 'explanation' in v:
                if len(v['explanation']) < 50: bad.append((lid, qid, '解説が短い')); continue
                q['explanation'] = v['explanation']
            for k, t in (v.get('wrongChoiceExplanations') or {}).items():
                if k not in q['wrongChoiceExplanations']: bad.append((lid, qid, f'×{k} は誤答ではない')); continue
                q['wrongChoiceExplanations'][k] = t
            n += 1
        json.dump(d, open(op, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(op, 'a', encoding='utf-8').write('\n')
    print('取り込んだ問題', n, '取り込めなかった', len(bad))
    for b in bad[:20]: print('  ', b)
