# SAA-C03 追加レッスン（out/<id>.json）の機械チェック
#   python -I check.py            … 全部
#   python -I check.py l-ps1      … 1本だけ
import json, os, re, sys, collections, glob
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..')); from tailcheck import bad as _tail
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, '..', '..', '..', 'Resources')
sys.stdout.reconfigure(encoding='utf-8')

def norm(s): return re.sub(r'[\s、。「」（）()？?]', '', s)
old_text = {}
for p in glob.glob(os.path.join(D, 'out', 'l-*.json')):
    try:
        for q in json.load(open(p, encoding='utf-8')).get('questions', []):
            old_text.setdefault(norm(q.get('question', '')), q.get('id'))
    except Exception: pass
for q in json.load(open(os.path.join(R, 'saa_questions.json'), encoding='utf-8')):
    old_text.setdefault(norm(q.get('question', '')), q.get('id'))
BAD = re.compile(r'[#*|◎]|\*\*')
# 旧名称・廃止サービス（「旧」と一緒なら可）・数値・選択肢番号
OLDNAME = re.compile(r'(?<!旧)(?<!旧称)(?<!旧名)(Kinesis Data Firehose|Amazon QuickSight|AWS Single Sign-On|AWS SSO|Amazon Elasticsearch Service|CodeCommit|Lightsail)')
NUM = re.compile(r'[0-9０-９.]+\s?(%|％|ミリ秒|円|ドル|日間|か所)|99\.9')
NUMREF = re.compile(r'[0-9０-９]番目?の(選択肢|記述)|[0-9０-９]番[はがのをで、。]|選択肢[0-9０-９ア-エA-D]')

def filler(Q):
    """3問以上で同じ文（10字以上）を使い回していたら指摘する"""
    c = collections.Counter()
    for q in Q:
        texts = [q.get('explanation', '')] + list((q.get('wrongChoiceExplanations') or {}).values())
        for s in set(x.strip() for t in texts for x in re.split(r'(?<=[。．])', t) if len(x.strip()) >= 10):
            c[s] += 1
    return [f'定型文の使い回し（{n}問）: {s[:40]}' for s, n in c.items() if n >= 4]

def check(path):
    e = []
    try: d = json.load(open(path, encoding='utf-8'))
    except Exception as x: return [f'JSONが読めない: {x}'], None
    L, Q, C, H = d.get('lesson', {}), d.get('questions', []), d.get('cards', {}), d.get('hints', {})
    lid = L.get('id'); ab = lid[2:] if lid else '?'
    want = [f'b-{ab}-{i:02d}' for i in range(1, 16)] + [f'q-{ab}-{i:02d}' for i in range(1, 16)] + [f'd-{ab}-{i:02d}' for i in range(1, 11)]
    ids = [q.get('id') for q in Q]
    if ids != want: e.append(f'問題IDが規定と違う（{len(ids)}問）: 不足{sorted(set(want)-set(ids))[:5]} 余分{sorted(set(ids)-set(want))[:5]}')
    secs = L.get('sections', [])
    body = ''.join(s.get('body', '') for s in secs)
    if not (5 <= len(secs) <= 8): e.append(f'節の数 {len(secs)}')
    if not (5000 <= len(body) <= 11500):  # 2026-12-14 正確さのための条件書き足しで少し緩めた
        e.append(f'本文 {len(body)}字')
    m = BAD.search(body)
    if m: e.append(f'本文に禁止記号/表現: {m.group(0)}')
    for rx, nm in ((OLDNAME, '旧名称/廃止'), (NUM, '数値')):
        for mm in rx.finditer(body): e.append(f'本文 {nm}: {body[max(0,mm.start()-15):mm.end()+5]}')
    for k in ['title', 'summary', 'domain', 'estimatedMinutes']:
        if not L.get(k): e.append(f'lesson.{k} が無い')
    e += filler(Q)
    pos = collections.Counter()
    for q in Q:
        qi = q.get('id'); ch = q.get('choices', []); ca = q.get('correctAnswers', [])
        if len(ch) != 4 or len(set(ch)) != 4: e.append(f'{qi} 選択肢が4つでない/重複')
        if len(ca) != 1 or not (0 <= ca[0] < 4): e.append(f'{qi} 正解番号'); continue
        pos[ca[0]] += 1
        w = q.get('wrongChoiceExplanations') or {}
        if sorted(w) != sorted(str(i) for i in range(4) if i != ca[0]): e.append(f'{qi} ×の理由のキー {sorted(w)}')
        for k in ['explanation', 'domain', 'service', 'difficulty', 'tags']:
            if not q.get(k): e.append(f'{qi} {k} が無い')
        if q.get('domain') != L.get('domain'): e.append(f'{qi} domain がレッスンと違う')
        if any(BAD.search(x) for x in ch + [q['question']]): e.append(f'{qi} 禁止記号')
        if old_text.get(norm(q['question'])) not in (None, qi): e.append(f'{qi} {old_text[norm(q["question"])]} と同じ問題文')
        alltext = q['question'] + ''.join(ch) + q.get('explanation', '') + ''.join((q.get('wrongChoiceExplanations') or {}).values())
        for rx, nm in ((OLDNAME, '旧名称/廃止'), (NUM, '数値'), (NUMREF, '選択肢番号')):
            mm = rx.search(alltext)
            if mm: e.append(f'{qi} {nm}: {mm.group(0)}')
        exq = q.get('explanation', '')
        if not (60 <= len(exq) <= 260): e.append(f'{qi} 解説 {len(exq)}字（60〜260字。×の理由の文を貼り足さず、この問題に固有の根拠で書く）')
        if any(len(v) >= 10 and v.strip() in exq for v in (q.get('wrongChoiceExplanations') or {}).values()): e.append(f'{qi} 解説に×の理由の文をそのまま混ぜている（字数合わせ禁止）')
        stem = re.sub(r'(はどれ.*|として.*適切.*)$', '', q.get('question', ''))
        texts = list((q.get('wrongChoiceExplanations') or {}).values()) + [q.get('explanation', '')]
        if (len(stem) >= 12 and sum(stem[:12] in t for t in texts) >= 2) or sum(('条件には合いません' in t or '条件に合います' in t) for t in texts) >= 2:
            e.append(f'{qi} 解説・×の理由が問題文を引用して当てはめるだけの型（「〜という条件には合いません」）。その選択肢が何で、なぜ合わないかを自分の言葉で書く')
        lens = [len(c) for c in ch]
        if lens[ca[0]] == max(lens) and max(lens) > 1.6 * sorted(lens)[-2]: e.append(f'{qi} 正解だけ長い {lens}')
        if any(re.search(r'[（(][^（）()]+[)）]\s*$', c) for c in ch): e.append(f'{qi} 選択肢末尾の括弧書き')
        if _tail(q): e.append(f'{qi} ×の理由が同じ節で終わる（選択肢ごとに違う理由を書く）: {_tail(q)}')
        h = H.get(qi, '')
        if not (12 <= len(h) <= 100): e.append(f'{qi} ヒント {len(h)}字')
        if h and ch[ca[0]] and len(ch[ca[0]]) >= 4 and ch[ca[0]] in h: e.append(f'{qi} ヒントに正解の文言')
    if pos and (max(pos.values()) > 14 or min(pos[i] for i in range(4)) < 6): e.append(f'正解位置の偏り {dict(sorted(pos.items()))}')
    # cards
    quiz_in_cards = []
    # 「要点 1」「要点 2」…のように、同じ名前に番号を付けただけの見出しは中身が分からない
    _nm = [u.get('title', '') for u in C.get('units', [])] + [c.get('head', '') for u in C.get('units', []) for c in u.get('cards', []) if c.get('t') == 'point']
    _st = collections.Counter(re.sub(r'\s?[0-9０-９]+$', '', x) for x in _nm if re.search(r'[0-9０-９]+$', x))
    for k, v in _st.items():
        if v >= 2: e.append(f'番号を付けただけの見出しが{v}個（中身が分かる見出しにする）: {k}…')
    for u in C.get('units', []):
        if len(u.get('title', '')) > 14: e.append(f'区切り名が長い: {u.get("title")}')
        n_point = 0
        for c in u.get('cards', []):
            if c.get('t') not in ('point', 'quiz') or (c.get('t') == 'quiz' and set(c) != {'t', 'q'}) or (c.get('t') == 'point' and not (c.get('head') and c.get('body'))):
                e.append(f'カードの形が違う: {json.dumps(c, ensure_ascii=False)[:60]}'); continue
            if c.get('t') == 'quiz':
                quiz_in_cards.append(c.get('q'))
                if n_point == 0: e.append(f'{c.get("q")} が区切りの先頭（根拠カードより前）')
            else:
                n_point += 1
                if len(c.get('body', '')) > 150: e.append(f'カード本文が150字超: {c.get("head")}')
                if len(c.get('head', '')) > 16: e.append(f'カード見出しが16字超: {c.get("head")}')
                if BAD.search(c.get('body', '') + c.get('head', '')): e.append(f'カードに禁止記号: {c.get("head")}')
    b = [x for x in want if x.startswith('b-')]
    if sorted(quiz_in_cards) != sorted(b): e.append(f'カードの問題が基礎15問と一致しない（不足{sorted(set(b)-set(quiz_in_cards))} 余分{sorted(set(quiz_in_cards)-set(b))}）')
    if C.get('id') != lid: e.append('cards.id が違う')
    if not (3 <= len(d.get('glossary', [])) <= 6): e.append('glossary の数')
    return e, dict(sorted(pos.items()))

targets = sys.argv[1:] or [os.path.basename(p)[:-5] for p in sorted(glob.glob(os.path.join(D, 'out', 'l-*.json')))]
allok = True
for t in targets:
    p = os.path.join(D, 'out', t + '.json')
    if not os.path.exists(p): print(t, 'まだ無い'); allok = False; continue
    e, pos = check(p)
    print(t, 'OK' if not e else f'NG {len(e)}件', pos)
    for x in e[:25]: print('  -', x)
    allok &= not e
sys.exit(0 if allok else 1)
