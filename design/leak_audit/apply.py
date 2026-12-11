# Codex の直し案（jobs/out_*.md）を検査して Resources/*_questions.json に入れる
#   python apply.py          … 検査だけ（入れない）。結果は review.md
#   python apply.py --write  … 検査を通ったものだけ入れる
import json, glob, os, re, sys, collections
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..', 'Resources')
WRITE = '--write' in sys.argv
ABS = re.compile(r'必ず|常に|すべて|全て|一切|絶対|自動的に|だけで|完全に')
PAREN = re.compile(r'\s*[（(][^（）()]*[)）]')

def core(s):  # 括弧書きと空白を除いた中身
    return re.sub(r'\s', '', PAREN.sub('', s))

def grams(s, n=2):
    s = re.sub(r'\s', '', s); return {s[i:i+n] for i in range(len(s)-n+1)} or {s}

def sim(a, b):
    ga, gb = grams(a), grams(b); return len(ga & gb) / max(len(ga | gb), 1)

props = {}
OVR = os.path.join(D, 'jobs2')
for f in sorted(glob.glob(os.path.join(D, 'jobs', 'out_*.md'))) + sorted(glob.glob(os.path.join(OVR, 'out_*.md'))):
    for line in open(f, encoding='utf-8'):
        line = line.strip()
        if not line.startswith('{'): continue
        try: p = json.loads(line)
        except Exception: print('JSON崩れ', f, line[:80]); continue
        props[(os.path.basename(f)[4:].rsplit('_',1)[0], p['id'])] = p

ok, ng = [], []
stat = collections.Counter()
for f in sorted(glob.glob(os.path.join(R, '*_questions.json'))):
    key = os.path.basename(f).split('_')[0]
    qs = json.load(open(f, encoding='utf-8')); changed = 0
    for q in qs:
        p = props.get((key, q['id']))
        if not p or p.get('skip'): continue
        ch, new = q['choices'], p.get('choices') or []
        ca = q['correctAnswers']; wrong = {int(k): v for k, v in (p.get('wrong') or {}).items()}
        errs = []
        if len(new) != len(ch): errs.append('選択肢の数が違う')
        if any('◎' in c or re.match(r'^\s*\d+[.．]', c) for c in new): errs.append('◎や番号が混ざった')
        if any(not c.strip() for c in new): errs.append('空の選択肢')
        if len(set(new)) != len(new): errs.append('同じ選択肢が2つ')
        if any(k in ca or k >= len(ch) for k in wrong): errs.append('正解の番号に×の理由')
        if not errs and not p.get('force'):
            for i in range(len(ch)):
                if ch[i] == new[i]: continue
                same_core = core(ch[i]) == core(new[i]) or core(new[i]) in core(ch[i])
                if i in ca:
                    if not same_core and sim(core(ch[i]), core(new[i])) < 0.35:
                        errs.append(f'正解の中身が変わりすぎ: {ch[i]} → {new[i]}')
                elif not same_core and i not in wrong and sim(core(ch[i]), core(new[i])) < 0.4:
                    errs.append(f'誤答{i+1}を差し替えたのに×の理由がない')
                if i not in ca and ABS.search(new[i]) and not ABS.search(ch[i]):
                    errs.append(f'誤答{i+1}に言い切りの言葉が増えた（それだけで誤りと分かる）: {new[i]}')
        rec = {'exam': key, 'id': q['id'], 'type': p.get('type'), 'why': p.get('why'),
               'question': q['question'], 'new_question': p.get('question'), 'before': ch, 'after': new, 'correct': ca, 'wrong': wrong}
        if errs:
            rec['errs'] = errs; ng.append(rec); continue
        if ch == new and not p.get('question'): continue
        ok.append(rec); stat[(key, p.get('type'))] += 1
        if WRITE:
            q['choices'] = new
            if p.get('question'): q['question'] = p['question']
            if wrong:
                w = dict(q.get('wrongChoiceExplanations') or {})
                for k, v in wrong.items(): w[str(k)] = v
                q['wrongChoiceExplanations'] = w
            changed += 1
    if WRITE and changed:
        # 元ファイルと同じ形（インデント・改行コード・末尾改行）で書く
        raw = open(f, 'rb').read().decode('utf-8'); t = raw.replace('\r\n', '\n')
        l2 = t.split('\n')[1]; ind = len(l2) - len(l2.lstrip())
        out = json.dumps(qs, ensure_ascii=False, indent=ind) + ('\n' if t.endswith('\n') else '')
        if '\r\n' in raw: out = out.replace('\n', '\r\n')
        open(f, 'wb').write(out.encode('utf-8'))

with open(os.path.join(D, 'review.md'), 'w', encoding='utf-8') as o:
    o.write(f'# 入れる {len(ok)} 問 / 保留 {len(ng)} 問\n\n')
    for title, lst in (('保留（要確認）', ng), ('入れる', ok)):
        o.write(f'## {title}\n\n')
        for r in lst:
            o.write(f"### {r['exam']} {r['id']} [{r['type']}] {r['why']}\n")
            if r.get('errs'): o.write('**保留理由**: ' + ' / '.join(r['errs']) + '\n')
            o.write(f"問題: {r['question']}\n")
            if r.get('new_question'): o.write(f"→ 新しい問題文: {r['new_question']}\n")
            for i, (b, a) in enumerate(zip(r['before'], r['after'] + [''] * len(r['before']))):
                mark = '◎' if i in r['correct'] else '　'
                o.write(f"- {mark}{b}" + (f"  →  {a}" if a != b else '') + '\n')
            o.write('\n')
json.dump(ng, open(os.path.join(D, 'held.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(ok, open(os.path.join(D, 'applied.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('proposals', len(props), 'ok', len(ok), 'hold', len(ng))
print(sorted(collections.Counter(k for k, _ in stat.elements()).items()))
print(collections.Counter(t for _, t in stat.elements()))
