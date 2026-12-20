# Python 3 エンジニア認定基礎試験 レッスン（out/<id>.json）の機械チェック
#   python -I check.py            … 全部
#   python -I check.py l-ps1      … 1本だけ
import json, os, re, sys, collections, glob, subprocess, tempfile
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..')); from tailcheck import bad as _tail
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, '..', '..', 'Resources')
sys.stdout.reconfigure(encoding='utf-8')

def norm(s): return re.sub(r'[\s、。「」（）()？?]', '', s)
old_text = {}
for p in glob.glob(os.path.join(D, 'out', 'l-*.json')):
    try:
        for q in json.load(open(p, encoding='utf-8')).get('questions', []):
            old_text.setdefault(norm(q.get('question', '')), q.get('id'))
    except Exception: pass
BAD = re.compile(r'◎|\*\*[^*\n]+\*\*|^#{1,3} |\|\s*-{3}', re.M)
FENCE = re.compile(r'^[ \t]*```(\w*)[ \t]*\n(.*?)\n[ \t]*```[ \t]*$', re.M | re.S)
def prose(t): return FENCE.sub('', t)
def blocks(t): return [(m.group(1), m.group(2)) for m in FENCE.finditer(t)]
PY39 = r'C:\Users\user\AppData\Roaming\uv\python\cpython-3.9-windows-x86_64-none\python.exe'
RUNNER = os.path.join(D, 'runner.py')
def _call(mode, code):
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, 'q.py')
        open(p, 'w', encoding='utf-8').write(code + '\n')
        try:
            r = subprocess.run([PY39, '-I', '-X', 'utf8', RUNNER, mode, p], cwd=td, capture_output=True, text=True,
                               encoding='utf-8', errors='replace', timeout=8, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired: return None, '時間切れ'
    if r.returncode != 0: return None, 'runner 失敗: ' + r.stderr.strip()[-200:]
    return r.stdout, None
def run_code(code):
    out, err = _call('run', code)
    if err: return None, err
    return (out[:-1] if out.endswith('\n') else out), None
def syntax_err(code):  # Python 3.9 で文法エラーなら「行:内容」、OKなら None
    out, err = _call('syntax', code)
    if err: return err
    out = out.strip()
    return None if out == 'OK' else out
def sp(t): return t.replace('\n', ' ').strip()
# 旧名称・廃止サービス（「旧」と一緒なら可）・数値・選択肢番号
OLDNAME = re.compile(r'(?!)')  # 旧名称の確認なし
NUM = re.compile(r'合格(点|ライン|基準).{0,6}[0-9０-９]+|[0-9０-９]+\s?問.{0,4}(出題|で構成)')
NUMREF = re.compile(r'[0-9０-９]番目?の(選択肢|記述)|[0-9０-９]番[はがのをで、。]|選択肢[0-9０-９ア-エA-D]')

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
    body = '\n'.join(s.get('body', '') for s in secs)
    if not (5 <= len(secs) <= 7): e.append(f'節の数 {len(secs)}')
    if not (6000 <= len(body) <= 9500): e.append(f'本文 {len(body)}字')
    m = BAD.search(prose(body))
    for s in secs:
        sb = s.get('body', '')
        for mx in re.finditer(r'```python[ \t]*\n(.*?)\n[ \t]*```[ \t]*\n\s*```text[ \t]*\n(.*?)\n[ \t]*```', sb, re.S):
            exp = mx.group(2)
            if exp.lstrip().startswith(('>>>', '$', '(')): continue
            got, err = run_code(mx.group(1))
            if err: e.append(f'本文のコード例 実行{err}（{s.get("heading")}）')
            elif got.rstrip() != exp.rstrip(): e.append(f'本文のコード例の結果が違う（{s.get("heading")}）: 実際={got!r} 書いた値={exp!r}')
        for lang, code in blocks(sb):
            if lang not in ('python', 'text'): e.append(f'本文のコードの囲みに python/text が無い: {s.get("heading")}')
            if lang == 'python':
                se = syntax_err(code)
                if se: e.append(f'本文のコードが文法エラー（{s.get("heading")}）: {se}')
            if code.count('\n') >= 15: e.append(f'本文のコードが15行超: {s.get("heading")}')
            if '\t' in code or '\u3000' in code: e.append(f'本文のコードにタブ/全角空白: {s.get("heading")}')
    if m: e.append(f'本文に禁止記号/表現: {m.group(0)}')
    for rx, nm in ((OLDNAME, '旧名称/廃止'), (NUM, '数値')):
        for mm in rx.finditer(body): e.append(f'本文 {nm}: {body[max(0,mm.start()-15):mm.end()+5]}')
    for k in ['title', 'summary', 'domain', 'estimatedMinutes']:
        if not L.get(k): e.append(f'lesson.{k} が無い')
    pos = collections.Counter(); n_code = 0; n_run = 0
    for q in Q:
        qi = q.get('id'); ch = q.get('choices', []); ca = q.get('correctAnswers', [])
        if len(ch) != 4 or len(set(ch)) != 4: e.append(f'{qi} 選択肢が4つでない/重複')
        if len(ca) != 1 or not (0 <= ca[0] < 4): e.append(f'{qi} 正解番号'); continue
        pos[ca[0]] += 1
        w = q.get('wrongChoiceExplanations') or {}
        if sorted(w) != sorted(str(i) for i in range(4) if i != ca[0]): e.append(f'{qi} ×の理由のキー {sorted(w)}')
        for k in ['explanation', 'domain', 'service', 'difficulty', 'tags']:
            if not q.get(k): e.append(f'{qi} {k} が無い')
        if q.get('domain') != L.get('domain') and not (lid == 'l-cs1' and q.get('domain') in ('basics', 'control', 'data', 'modules', 'errors', 'stdlib')): e.append(f'{qi} domain がレッスンと違う')
        if any(BAD.search(prose(x)) for x in ch + [q['question']]): e.append(f'{qi} 禁止記号')
        if any('\n' in c for c in ch): e.append(f'{qi} 選択肢に改行')
        qb = blocks(q['question'])
        if '```' in q['question'] and not qb: e.append(f'{qi} コードの囲みが閉じていない')
        pyb = [c for lang, c in qb if lang == 'python']
        if any(lang not in ('python', 'text') for lang, _ in qb): e.append(f'{qi} コードの囲みに python/text が無い')
        for c in pyb:
            se = syntax_err(c)
            if se and not q.get('syntaxErrorOK'): e.append(f'{qi} コードが文法エラー（Python 3.9）: {se}')
            if c.count('\n') >= 12: e.append(f'{qi} コードが12行超')
            if '\t' in c or '\u3000' in c: e.append(f'{qi} コードにタブ/全角空白')
        if pyb: n_code += 1
        run = q.get('run')
        if run is not None:
            n_run += 1
            code = '\n'.join(pyb)
            if not pyb: e.append(f'{qi} run があるのに問題文に python のコードが無い')
            else:
                got, err = run_code(code)
                want_out = str(run.get('stdout', ''))
                if want_out.endswith('\n'): want_out = want_out[:-1]
                if err: e.append(f'{qi} 実行 {err}')
                elif got != want_out: e.append(f'{qi} 実行結果が run.stdout と違う: 実際={got!r} 書いた値={want_out!r}')
                elif run.get('choice', True) and sp(ch[ca[0]]) != sp(got): e.append(f'{qi} 正解の選択肢が実行結果と違う: 実際={sp(got)!r} 正解={ch[ca[0]]!r}')
                elif run.get('choice', True) and any(sp(c) == sp(got) for i, c in enumerate(ch) if i != ca[0]): e.append(f'{qi} 誤答にも実行結果と同じものがある')
        elif pyb and re.search(r'出力|表示され|実行結果|実行すると|例外|結果はどれ|値はどれ|戻り値|返る値|中身はどれ', q['question']): e.append(f'{qi} 結果を問う問題に run が無い')
        if not pyb and re.search(r'print\(|>>> |^\s*(for|def|if|while|class) .*:\s*$', q['question'], re.M) and '\n' in q['question'] and '```' not in q['question']: e.append(f'{qi} 複数行のコードを「```python」で囲んでいない')
        if old_text.get(norm(q['question'])) not in (None, qi): e.append(f'{qi} {old_text[norm(q["question"])]} と同じ問題文')
        alltext = q['question'] + ''.join(ch) + q.get('explanation', '') + ''.join((q.get('wrongChoiceExplanations') or {}).values())
        for rx, nm in ((OLDNAME, '旧名称/廃止'), (NUM, '数値'), (NUMREF, '選択肢番号')):
            mm = rx.search(alltext)
            if mm: e.append(f'{qi} {nm}: {mm.group(0)}')
        lens = [len(c) for c in ch]
        if lens[ca[0]] == max(lens) and max(lens) > 1.6 * sorted(lens)[-2]: e.append(f'{qi} 正解だけ長い {lens}')
        if any(re.search(r'[（(][^（）()]+[)）]\s*$', c) for c in ch): e.append(f'{qi} 選択肢末尾の括弧書き')
        if _tail(q): e.append(f'{qi} ×の理由が同じ節で終わる（選択肢ごとに違う理由を書く）: {_tail(q)}')
        h = H.get(qi, '')
        if not (12 <= len(h) <= 100): e.append(f'{qi} ヒント {len(h)}字')
        if h and ch[ca[0]] and len(ch[ca[0]]) >= 4 and ch[ca[0]] in h: e.append(f'{qi} ヒントに正解の文言')
    if n_code < 20: e.append(f'コードを含む問題が {n_code} 問（20問以上）')
    if n_run < 10: e.append(f'出力を確かめる問題（run）が {n_run} 問（10問以上）')
    # 使い回しの定型文（×の理由・解説で同じ文が3問以上に出る）
    sent = collections.Counter()
    for q in Q:
        seen = set()
        for t in list((q.get('wrongChoiceExplanations') or {}).values()) + [q.get('explanation', '')]:
            for x in re.split(r'(?<=。)', t):
                x = x.strip()
                if len(x) >= 12 and x not in seen: seen.add(x); sent[x] += 1
    for x, n in sent.most_common():
        if n < 3: break
        e.append(f'同じ文が{n}問の解説・×の理由に使い回されている: {x[:40]}')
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
                if len(prose(c.get('body', ''))) > 150: e.append(f'カード本文が150字超: {c.get("head")}')
                for lang, code in blocks(c.get('body', '')):
                    if code.count('\n') >= 8: e.append(f'カードのコードが8行超: {c.get("head")}')
                    if lang == 'python':
                        se = syntax_err(code)
                        if se: e.append(f'カードのコードが文法エラー（{c.get("head")}）: {se}')
                if len(c.get('head', '')) > 16: e.append(f'カード見出しが16字超: {c.get("head")}')
                if BAD.search(prose(c.get('body', '')) + c.get('head', '')): e.append(f'カードに禁止記号: {c.get("head")}')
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
