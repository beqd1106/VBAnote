# Codex のヒント直し案（jobs/out_*.md）を検査して、Resources の hints と ×の理由に入れる
#   python apply.py          … 検査だけ。結果は review.md
#   python apply.py --write  … 通ったものを Resources と Web の data/ に入れる
import json, glob, os, re, sys, collections
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..', 'Resources')
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
WRITE = '--write' in sys.argv
P = re.compile(r'[（(][^（）()]*[)）]')
VAGUE = re.compile(r'^(.{0,12})(を)?(思い出し|考え)(ます|ましょう)。?$')

def core(s): return re.sub(r'^(AWS|Amazon)\s*', '', P.sub('', s)).strip()

def answer_terms(q):
    ch, ca = q['choices'], q['correctAnswers']; wrong = [ch[i] for i in range(len(ch)) if i not in ca]
    t = []
    for i in ca:
        t += [core(ch[i])] + [m.strip('（）()') for m in P.findall(ch[i])] + re.findall(r'[A-Z][A-Za-z0-9]{2,}', ch[i])
    return [x for x in set(t) if len(x) >= 3 and not any(x in w for w in wrong) and x not in q['question']]

def dump_like(path, obj):
    """元ファイルと同じ形（インデント・区切り・改行コード・末尾改行）で書く"""
    raw = open(path, 'rb').read().decode('utf-8'); t = raw.replace('\r\n', '\n')
    if '\n' in t.strip():
        l2 = t.split('\n')[1]; out = json.dumps(obj, ensure_ascii=False, indent=len(l2) - len(l2.lstrip()))
    else:
        out = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    out += '\n' if t.endswith('\n') else ''
    if '\r\n' in raw: out = out.replace('\n', '\r\n')
    open(path, 'wb').write(out.encode('utf-8'))

props = {}
for f in sorted(glob.glob(os.path.join(D, 'jobs', 'out_*.md'))) + sorted(glob.glob(os.path.join(D, 'jobs2', 'out_*.md'))):
    k = os.path.basename(f)[4:].rsplit('_', 1)[0]
    for line in open(f, encoding='utf-8'):
        line = line.strip()
        if line.startswith('{'):
            try: p = json.loads(line); props[(k, p['id'])] = p
            except Exception: print('JSON崩れ', f, line[:60])

ok, ng = [], []; stat = collections.Counter()
for f in sorted(glob.glob(os.path.join(R, '*_questions.json'))):
    k = os.path.basename(f).split('_')[0]
    qs = json.load(open(f, encoding='utf-8')); hp = os.path.join(R, f'{k}_hints.json'); hints = json.load(open(hp, encoding='utf-8'))
    qch = hch = 0
    for q in qs:
        p = props.get((k, q['id']))
        if not p or p.get('skip'): continue
        terms = answer_terms(q); errs = []
        nh = (p.get('hint') or '').strip(); wrong = {int(a): b.strip() for a, b in (p.get('wrong') or {}).items()}
        if nh:
            if len(nh) < 15 or VAGUE.match(nh): errs.append('ヒントが短すぎ・中身がない')
            if any(t in nh for t in terms): errs.append('新しいヒントにまだ正解の語')
            if '括弧' in nh: errs.append('新しいヒントが括弧に触れる')
        for i, r in wrong.items():
            if i in q['correctAnswers'] or i >= len(q['choices']): errs.append(f'正解の番号{i+1}に×の理由')
            elif not r: errs.append('空の×の理由')
            elif any(t in r for t in terms): errs.append(f'×{i+1}の新しい理由にまだ正解の語')
        rec = {'exam': k, 'id': q['id'], 'why': p.get('why'), 'question': q['question'],
               'choices': q['choices'], 'correct': q['correctAnswers'],
               'old_hint': hints.get(q['id']), 'new_hint': nh or None,
               'old_wrong': {i: (q.get('wrongChoiceExplanations') or {}).get(str(i)) for i in wrong}, 'new_wrong': wrong}
        if not nh and not wrong: continue
        if errs and not p.get('force'): rec['errs'] = errs; ng.append(rec); continue
        ok.append(rec); stat[k] += 1
        if WRITE:
            if nh: hints[q['id']] = nh; hch += 1
            if wrong:
                w = dict(q.get('wrongChoiceExplanations') or {})
                for i, r in wrong.items(): w[str(i)] = r
                q['wrongChoiceExplanations'] = w; qch += 1
    if WRITE:
        if qch:
            dump_like(f, qs); dump_like(os.path.join(WEB, os.path.basename(f)), qs)
        if hch:
            dump_like(hp, hints); dump_like(os.path.join(WEB, os.path.basename(hp)), hints)

with open(os.path.join(D, 'review.md'), 'w', encoding='utf-8') as o:
    o.write(f'# ヒントの答えばれ修正：入れる {len(ok)} 問 / 保留 {len(ng)} 問\n\n')
    for title, lst in (('保留（要確認）', ng), ('入れる', ok)):
        o.write(f'## {title}\n\n')
        for r in lst:
            o.write(f"### {r['exam']} {r['id']} — {r['why']}\n")
            if r.get('errs'): o.write('**保留理由**: ' + ' / '.join(r['errs']) + '\n')
            o.write(f"問題: {r['question']}\n選択肢: " + ' / '.join(('◎' if i in r['correct'] else '') + c for i, c in enumerate(r['choices'])) + '\n')
            if r['new_hint']: o.write(f"- ヒント 旧: {r['old_hint']}\n- ヒント 新: {r['new_hint']}\n")
            for i, nw in r['new_wrong'].items(): o.write(f"- ×{i+1} 旧: {r['old_wrong'].get(i)}\n- ×{i+1} 新: {nw}\n")
            o.write('\n')
json.dump(ng, open(os.path.join(D, 'held.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('proposals', len(props), 'ok', len(ok), 'hold', len(ng)); print(dict(stat))
