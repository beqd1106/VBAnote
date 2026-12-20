# SAA-C03 既存レッスンの追加ドリル（drill_out/<lessonId>.json）の機械チェック
#   python -I check_drill.py            … 全部
#   python -I check_drill.py l-hist3    … 1本だけ
import json, os, re, sys, collections, glob
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..')); from tailcheck import bad as _tail
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, '..', '..', '..', 'Resources')
TARGET = 20

def norm(s): return re.sub(r'[\s、。「」（）()？?]', '', s)
L = {l['id']: l for l in json.load(open(os.path.join(R, 'saa_lessons.json'), encoding='utf-8'))}
OLDQ = json.load(open(os.path.join(R, 'saa_questions.json'), encoding='utf-8'))
old_text = {norm(q['question']): q['id'] for q in OLDQ}
old_ids = {q['id'] for q in OLDQ}
OLDNAME = re.compile(r'(?<!旧)(?<!旧称)(?<!旧名)(Kinesis Data Firehose|Amazon QuickSight|AWS Single Sign-On|AWS SSO|Amazon Elasticsearch Service|CodeCommit|Lightsail)')
NUM = re.compile(r'[0-9０-９.]+\s?(%|％|ミリ秒|円|ドル|日間|か所)|99\.9')
BAD = re.compile(r'[#*|◎]|\*\*')
NUMREF = re.compile(r'[0-9０-９]番目?の(選択肢|記述)|[0-9０-９]番[はがのをで、。]|選択肢[0-9０-９ア-エA-D]')

def need(lid): return max(0, TARGET - len(L[lid].get('drillQuizIds') or []))

def filler(Q):
    """3問以上で同じ文（10字以上）を使い回していたら指摘する"""
    c = collections.Counter()
    for q in Q:
        texts = [q.get('explanation', '')] + list((q.get('wrongChoiceExplanations') or {}).values())
        for s in set(x.strip() for t in texts for x in re.split(r'(?<=[。．])', t) if len(x.strip()) >= 10):
            c[s] += 1
    return [f'定型文の使い回し（{n}問）: {s[:40]}' for s, n in c.items() if n >= 4]

def check(lid):
    e = []
    p = os.path.join(D, 'drill_out', lid + '.json')
    try: d = json.load(open(p, encoding='utf-8'))
    except Exception as x: return [f'JSONが読めない: {x}'], None
    Q, H = d.get('questions', []), d.get('hints', {})
    ab = lid[2:]; n = need(lid)
    want = [f'qd-{ab}-{i:02d}' for i in range(1, n + 1)]
    ids = [q.get('id') for q in Q]
    if ids != want: e.append(f'問題IDが規定と違う（{len(ids)}問・必要{n}問）: 不足{sorted(set(want)-set(ids))[:5]} 余分{sorted(set(ids)-set(want))[:5]}')
    if set(ids) & old_ids: e.append(f'既存IDと重複: {sorted(set(ids) & old_ids)[:5]}')
    e += filler(Q)
    pos = collections.Counter(); seen = set()
    for q in Q:
        qi = q.get('id'); ch = q.get('choices', []); ca = q.get('correctAnswers', [])
        if len(ch) != 4 or len(set(ch)) != 4: e.append(f'{qi} 選択肢が4つでない/重複')
        if len(ca) != 1 or not (0 <= ca[0] < 4): e.append(f'{qi} 正解番号'); continue
        pos[ca[0]] += 1
        w = q.get('wrongChoiceExplanations') or {}
        if sorted(w) != sorted(str(i) for i in range(4) if i != ca[0]): e.append(f'{qi} ×の理由のキー {sorted(w)}')
        for k in ['explanation', 'domain', 'service', 'difficulty', 'tags']:
            if not q.get(k): e.append(f'{qi} {k} が無い')
        if q.get('domain') != L[lid]['domain']: e.append(f'{qi} domain がレッスンと違う')
        ex = q.get('explanation', '')
        if not (60 <= len(ex) <= 260): e.append(f'{qi} 解説 {len(ex)}字')
        if any(BAD.search(x) for x in ch + [q.get('question', '')]): e.append(f'{qi} 禁止記号')
        nt = norm(q.get('question', ''))
        if nt in old_text: e.append(f'{qi} 既存 {old_text[nt]} と同じ問題文')
        if nt in seen: e.append(f'{qi} 同じ問題文が2つ')
        seen.add(nt)
        alltext = q['question'] + ''.join(ch) + ex + ''.join(w.values())
        for rx, nm in ((OLDNAME, '旧名称/廃止'), (NUM, '数値')):
            m2 = rx.search(alltext)
            if m2: e.append(f'{qi} {nm}: {m2.group(0)}')
        mm = NUMREF.search(alltext)
        if mm: e.append(f'{qi} 選択肢番号: {mm.group(0)}')
        exq = q.get('explanation', '')
        if any(len(v) >= 10 and v.strip() in exq for v in (q.get('wrongChoiceExplanations') or {}).values()): e.append(f'{qi} 解説に×の理由の文をそのまま混ぜている（字数合わせ禁止）')
        stem = re.sub(r'(はどれ.*|として.*適切.*)$', '', q.get('question', ''))
        texts = list((q.get('wrongChoiceExplanations') or {}).values()) + [q.get('explanation', '')]
        if (len(stem) >= 12 and sum(stem[:12] in t for t in texts) >= 2) or sum(('条件には合いません' in t or '条件に合います' in t) for t in texts) >= 2:
            e.append(f'{qi} 解説・×の理由が問題文を引用して当てはめるだけの型（「〜という条件には合いません」）。その選択肢が何で、なぜ合わないかを自分の言葉で書く')
        lens = [len(c) for c in ch]
        if lens[ca[0]] == max(lens) and max(lens) > 1.6 * sorted(lens)[-2]: e.append(f'{qi} 正解だけ長い {lens}')
        if any(re.search(r'[（(][^（）()]+[)）]\s*$', c) for c in ch): e.append(f'{qi} 選択肢末尾の括弧書き')
        cw = ch[ca[0]] if ch else ''
        for k, v in w.items():
            if len(cw) >= 4 and cw in v: e.append(f'{qi} ×の理由に正解の文言')
        if _tail(q): e.append(f'{qi} ×の理由が同じ節で終わる（選択肢ごとに違う理由を書く）: {_tail(q)}')
        h = H.get(qi, '')
        if not (12 <= len(h) <= 100): e.append(f'{qi} ヒント {len(h)}字')
        if h and len(cw) >= 4 and cw in h: e.append(f'{qi} ヒントに正解の文言')
    if n >= 8 and pos and (max(pos.values()) > n * 0.4 + 1 or min(pos[i] for i in range(4)) < n * 0.15 - 1):
        e.append(f'正解位置の偏り {dict(sorted(pos.items()))}')
    if set(H) != set(ids): e.append('ヒントの抜け/余分')
    return e, dict(sorted(pos.items()))

targets = sys.argv[1:] or list(L)
allok = True
for t in targets:
    if t not in L: print(t, '知らないレッスン'); allok = False; continue
    if need(t) == 0: print(t, '追加不要'); continue
    if not os.path.exists(os.path.join(D, 'drill_out', t + '.json')): print(t, 'まだ無い', f'（必要{need(t)}問）'); allok = False; continue
    e, pos = check(t)
    print(t, 'OK' if not e else f'NG {len(e)}件', pos)
    for x in e[:25]: print('  -', x)
    allok &= not e
sys.exit(0 if allok else 1)
