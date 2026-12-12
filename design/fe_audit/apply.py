# FE 校閲の確定案（verify_out_*.jsonl の adopt）を Resources・Web data・gen_multi PATCHES に入れる
#   python -I apply.py          … 検査だけ
#   python -I apply.py --write  … 書き込み
import json, glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, '..', '..', 'Resources')
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
GEN = 'C:/Users/user/Desktop/note系アプリ/note_factory/gen_multi.py'
WRITE = '--write' in sys.argv
NUMREF = re.compile(r'[0-9０-９]番目?の(選択肢|記述)|[0-9０-９]番[はがのをで、。]|選択肢[0-9０-９ア-エA-D]')

def dump_like(path, obj):
    raw = open(path, 'rb').read().decode('utf-8'); t = raw.replace('\r\n', '\n')
    if '\n' in t.strip():
        l2 = t.split('\n')[1]; out = json.dumps(obj, ensure_ascii=False, indent=len(l2) - len(l2.lstrip()))
    else:
        out = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    out += '\n' if t.endswith('\n') else ''
    if '\r\n' in raw: out = out.replace('\n', '\r\n')
    open(path, 'wb').write(out.encode('utf-8'))

Q = json.load(open(os.path.join(R, 'fe_questions.json'), encoding='utf-8'))
byid = {q['id']: q for q in Q}
recs = []
for f in sorted(glob.glob(os.path.join(D, 'verify_out_*.jsonl'))):
    for line in open(f, encoding='utf-8'):
        if line.strip(): recs.append(json.loads(line))
ok, ng, patches = 0, [], {}
for r in recs:
    if r.get('decision') != 'adopt' or not r.get('patch'): continue
    q = byid.get(r['id'])
    if not q: ng.append((r['id'], '問題が無い')); continue
    new = json.loads(json.dumps(q))
    p = r['patch']
    for k in ('question', 'choices', 'correctAnswers', 'explanation'):
        if k in p: new[k] = p[k]
    if 'wrongChoiceExplanations' in p:
        w = dict(new.get('wrongChoiceExplanations') or {}); w.update({str(k): v for k, v in p['wrongChoiceExplanations'].items()}); new['wrongChoiceExplanations'] = w
    ch, ca = new['choices'], new['correctAnswers']; why = []
    if len(ch) != len(q['choices']) or len(set(ch)) != len(ch): why.append('選択肢の数/重複')
    if any(a >= len(ch) for a in ca) or not ca: why.append('正解番号')
    if ca != q['correctAnswers']: why.append('正解番号が変わる（手で確認）')
    w = new.get('wrongChoiceExplanations') or {}
    if any(int(k) in ca or int(k) >= len(ch) for k in w): why.append('×の理由のキー')
    txt = new.get('explanation', '') + ''.join(w.values())
    if NUMREF.search(txt): why.append('番号に触れている: ' + NUMREF.search(txt).group(0))
    if '◎' in json.dumps(new, ensure_ascii=False): why.append('◎')
    if why: ng.append((r['id'], '・'.join(why))); continue
    ok += 1; patches[r['id']] = {k: new[k] for k in ('question', 'choices', 'correctAnswers', 'explanation', 'wrongChoiceExplanations') if new.get(k) != q.get(k)}
print('採用', ok, '保留', len(ng))
for x in ng: print('  保留', x)
if not WRITE: sys.exit(0)
for base in (R, WEB):
    path = os.path.join(base, 'fe_questions.json'); QQ = json.load(open(path, encoding='utf-8'))
    for q in QQ:
        if q['id'] in patches: q.update(patches[q['id']])
    dump_like(path, QQ)
src = open(GEN, encoding='utf-8').read()
anchor = '    ("ITP", "questions", "q-sc-018"):'
assert anchor in src
lines = ''.join(f'    ("FE", "questions", "{i}"): {json.dumps(p, ensure_ascii=False)},  # 2026-12-13 FE校閲\n' for i, p in patches.items() if f'("FE", "questions", "{i}")' not in src)
open(GEN, 'w', encoding='utf-8').write(src.replace(anchor, lines + anchor, 1))
json.dump(patches, open(os.path.join(D, 'applied.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('書き込み済み', len(patches))
