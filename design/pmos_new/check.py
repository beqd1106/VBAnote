# PMOS 新レッスン（out/<id>.json）の機械チェック
#   python -I check.py            … 全部
#   python -I check.py l-ps1      … 1本だけ
import json, os, re, sys, collections, glob
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, '..', '..', 'Resources')
sys.stdout.reconfigure(encoding='utf-8')

old_q = json.load(open(os.path.join(R, 'pmos_questions.json'), encoding='utf-8'))
old_ids = {q['id'] for q in old_q}
def norm(s): return re.sub(r'[\s、。「」（）()？?]', '', s)
old_text = {norm(q['question']): q['id'] for q in old_q}
BAD = re.compile(r'[#*|◎]|\*\*|日本PMO協会では|公式(の|教材)')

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
    if not (5000 <= len(body) <= 11000): e.append(f'本文 {len(body)}字')
    m = BAD.search(body)
    if m: e.append(f'本文に禁止記号/表現: {m.group(0)}')
    for k in ['title', 'summary', 'domain', 'estimatedMinutes']:
        if not L.get(k): e.append(f'lesson.{k} が無い')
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
        if norm(q['question']) in old_text: e.append(f'{qi} 既存 {old_text[norm(q["question"])]} と同じ問題文')
        lens = [len(c) for c in ch]
        if lens[ca[0]] == max(lens) and max(lens) > 1.6 * sorted(lens)[-2]: e.append(f'{qi} 正解だけ長い {lens}')
        if any(re.search(r'[（(][^（）()]+[)）]\s*$', c) for c in ch): e.append(f'{qi} 選択肢末尾の括弧書き')
        h = H.get(qi, '')
        if not (12 <= len(h) <= 100): e.append(f'{qi} ヒント {len(h)}字')
        if h and ch[ca[0]] and len(ch[ca[0]]) >= 4 and ch[ca[0]] in h: e.append(f'{qi} ヒントに正解の文言')
    if pos and (max(pos.values()) > 14 or min(pos[i] for i in range(4)) < 6): e.append(f'正解位置の偏り {dict(sorted(pos.items()))}')
    # cards
    quiz_in_cards = []
    for u in C.get('units', []):
        if len(u.get('title', '')) > 14: e.append(f'区切り名が長い: {u.get("title")}')
        n_point = 0
        for c in u.get('cards', []):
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
    if not (1 <= len(d.get('glossary', [])) <= 6): e.append('glossary の数')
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
