# 資格note の裏の作業を HUD（hud.html）に流すためのデータ作成（ローカル専用・外に出さない）
#   python -I progress.py --loop  … 2秒ごとに status.json を書き出す（重い取得は20秒ごとに別スレッド）
#   画面：python -m http.server 8790 --bind 127.0.0.1 を同じフォルダで → http://127.0.0.1:8790/hud.html
import glob, json, os, re, subprocess, sys, threading, time
from datetime import datetime
try: sys.stdout.reconfigure(encoding='utf-8')  # type: ignore[attr-defined]
except Exception: pass
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
WEB = 'C:/Users/user/Desktop/beqd1106-web-'
TASKS = glob.glob('C:/Users/user/AppData/Local/Temp/claude/*/*/tasks')
ACTIVE_SEC = 600  # Codex は調べもの中に数分ログが止まるので長めに
PROJECTS = [  # 組み込み済みの SAA・AZ-900 は外した（2026-12-14）
    ('pma', 'PMA', 'プロジェクトマネジメント・アソシエイト', 'design/new_exams/pma'),
    ('itil', 'ITIL', 'ファンデーション（Version 5）', 'design/new_exams/itil'),
    ('python', 'Python', 'Python 3 エンジニア認定基礎', 'design/new_exams/python'),
    ('bizlaw', 'ビジ法', 'ビジネス実務法務検定 3級', 'design/new_exams/bizlaw'),
]
ANSI = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')

def read(p, tail=None):
    try:
        with open(p, encoding='utf-8', errors='replace') as f:
            s = f.read()
        return s[-tail:] if tail else s
    except OSError: return ''
def mtime(p):
    try: return os.path.getmtime(p)
    except OSError: return 0

def last_line(p):
    for l in reversed(read(p, 4000).splitlines()):
        l = ANSI.sub('', l).strip()
        if len(l) > 3 and not l.startswith(('---', '```', '}', '{', ']', '[')): return l[:90]
    return ''

def lesson_ids(base):
    return [(m.group(1), m.group(3).strip()) for m in
            re.finditer(r'^\|\s*(l-[a-z]+\d+)\s*\|([^|]*)\|([^|]*)\|', read(os.path.join(base, 'LESSONS.md')), re.M)]

CODEX_OUT = [False]  # いま Codex の利用枠が切れているか（slow_loop が更新）

def lesson_state(base, lid, now, events, short):
    out, jd = os.path.join(base, 'out'), os.path.join(base, 'judge')
    f = dict(js=os.path.join(out, lid + '.json'), run=os.path.join(out, f'_run_{lid}.txt'),
             judge=os.path.join(jd, lid + '.md'), fix=os.path.join(jd, lid + '_fix.md'), final=os.path.join(jd, lid + '_final.md'),
             fixrun=os.path.join(jd, f'_fixrun_{lid}.txt'), jlog=os.path.join(jd, f'log_{lid}.txt'), flog=os.path.join(jd, f'log_{lid}_final.txt'))
    logs = {f['run']: '執筆', f['fixrun']: '修正', f['jlog']: '採点', f['flog']: '最終確認',
            os.path.join(jd, f'log_{lid}_agy.txt'): '別の目(Agy)', os.path.join(jd, f'_agyfix_{lid}.txt'): '修正(Agy)'}
    # 「利用枠切れ」は、ログに記録があり、かつ いま Codex の枠が本当に切れているときだけ（古いログで誤表示しない）
    limited = CODEX_OUT[0] and any('usage limit' in read(p, 2000) for p in logs if mtime(p))
    act = [p for p in logs if now - mtime(p) < ACTIVE_SEC]
    doing = live = ''
    if act:
        p = max(act, key=mtime); doing = logs[p]; live = last_line(p)
    for extra_f, lab2 in ((os.path.join(jd, f'{lid}_agy.md'), '別の目の確認（Agy）'), (os.path.join(jd, f'{lid}_agyfix.done'), 'Agy の修正を完了')):
        t = mtime(extra_f)
        if t and now - t < 8 * 3600:
            m = re.search(r'(\d+)/40', read(extra_f)[:200]) if extra_f.endswith('.md') else None
            n = sum(1 for l in read(extra_f).splitlines()[1:] if l.count('|') >= 3) if extra_f.endswith('.md') else 0
            events.append([t, 'Gemini', f'{short} {lid} {lab2}' + (f' → 本文で {m.group(1)}/40・指摘 {n}' if m else '')])
    for k, lab in (('js', '執筆を完了'), ('judge', '採点'), ('fix', '修正を完了'), ('final', '最終確認')):
        t = mtime(f[k])
        if t and now - t < 8 * 3600:
            extra = ''
            if k in ('judge', 'final'):
                txt = read(f[k]); m = re.search(r'(\d+)/40', txt[:300]); extra = f' → 本文で {m.group(1)}/40' if m else ''
                if k == 'final':
                    n = sum(1 for l in txt.splitlines()[1:] if l.count('|') >= 3)
                    extra += f'・指摘 {n}' if n else '・重大な指摘なし'
            events.append([t, 'Codex', f'{short} {lid} {lab}{extra}'])
    final = read(f['final']); nissue = 0
    if final.strip():
        st = 5; nissue = sum(1 for l in final.splitlines()[1:] if l.count('|') >= 3)
    elif mtime(f['fix']): st = 4
    elif read(f['judge']).strip(): st = 3
    elif mtime(f['js']): st = 2
    elif mtime(f['run']): st = 1
    else: st = 0
    lim = limited and st < 5 and not doing
    # カーソルを当てたときの詳細：各段階の時刻・採点の点数・最終確認の指摘（先頭2件）
    tm = {lab: datetime.fromtimestamp(mtime(f[k])).strftime('%m/%d %H:%M') for k, lab in
          (('run', '執筆開始'), ('js', '執筆完了'), ('judge', '採点'), ('fix', '修正'), ('final', '最終確認')) if mtime(f[k])}
    def score(p):
        m = re.search(r'(\d+)/40', read(p)[:300]); return m.group(1) + '/40' if m else ''
    issues = [re.sub(r'\s*\|\s*', ' ・ ', l.strip(' |'))[:110] for l in final.splitlines()[1:] if l.count('|') >= 3
              and not re.match(r'^\|?\s*[-:]+\s*\|', l) and '問題ID' not in l and '---' not in l][:3]
    return dict(id=lid, st=st, doing=doing, live=live, limited=lim, stalled=st == 1 and not act and not lim, nissue=nissue,
                tm=tm, js=score(f['judge']), fs=score(f['final']), iss=issues)

# ---- 重い取得（20秒ごと）----
SLOW = dict(gh=[], app_log=[], web_log=[], codex=0, gemini=0, limits=[])
def slow_loop():
    while True:
        try:
            r = subprocess.run(['gh', 'run', 'list', '-L', '5', '--json', 'workflowName,status,conclusion,createdAt,headBranch'],
                               cwd=ROOT, capture_output=True, text=True, encoding='utf-8', timeout=25)
            SLOW['gh'] = json.loads(r.stdout or '[]')
        except Exception: pass
        for key, path in (('app_log', ROOT), ('web_log', WEB)):
            try:
                r = subprocess.run(['git', 'log', '-4', '--format=%ct|%s'], cwd=path, capture_output=True, text=True, encoding='utf-8', timeout=10)
                SLOW[key] = [[int(a), b] for a, b in (l.split('|', 1) for l in r.stdout.splitlines() if '|' in l)]
            except Exception: pass
        try:
            r = subprocess.run(['powershell', '-NoProfile', '-Command',
                                "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'codex|agy|gemini' } | Select-Object -ExpandProperty CommandLine"],
                               capture_output=True, text=True, timeout=30)
            lines = [l for l in r.stdout.splitlines() if l.strip() and 'Get-CimInstance' not in l]
            SLOW['codex'] = sum(1 for l in lines if re.search(r'codex(\.js|\.exe|\s+exec)', l, re.I))
            SLOW['gemini'] = sum(1 for l in lines if re.search(r'\bagy\b|gemini', l, re.I) and 'mcp' not in l.lower())
        except Exception: pass
        SLOW['limits'] = limits()
        try:
            import codex_limits
            rl, at, blocked = codex_limits.read_limits(); u = ((rl or {}).get('primary') or {}).get('used_percent', 0)
            w = ((rl or {}).get('secondary') or {}).get('used_percent', 0)
            CODEX_OUT[0] = bool(u >= 97 or w >= 97 or (blocked and max(u, w) >= 85))
        except Exception: pass
        time.sleep(20)

def limits():
    """接続しているAIの利用枠（使った割合・戻る時刻）。取れないものは入れない"""
    out = []
    # Codex：セッション記録の rate_limits（codex_limits.py と共用）
    try:
        sys.path.insert(0, D); import codex_limits
        rl, at, blocked = codex_limits.read_limits()
        for key, lab in (('primary', '5時間枠'), ('secondary', '週の枠')):
            w = (rl or {}).get(key) or {}
            if 'used_percent' in w: out.append(dict(sys='Codex', win=lab, used=w['used_percent'], reset=w.get('resets_at', 0), at=at))
    except Exception: pass
    # Claude：ステータスラインが書き出した値
    try:
        cj = json.loads(read(os.path.expanduser('~/.claude/state/claude_rate.json')).lstrip('\ufeff'))
        rl = cj.get('rate_limits') or {}
        for key, lab in (('five_hour', '5時間枠'), ('seven_day', '週の枠'), ('seven_day_opus', '週の枠（Opus）')):
            w = rl.get(key) or {}
            if w.get('used_percentage') is not None:
                r = w.get('resets_at') or 0
                if isinstance(r, str):
                    try: r = datetime.fromisoformat(r.replace('Z', '+00:00')).timestamp()
                    except Exception: r = 0
                out.append(dict(sys='Claude', win=lab, used=w['used_percentage'], reset=r, at=cj.get('ts', 0)))
    except Exception: pass
    # Claude：ステータスラインの値が無いとき（またはデスクトップ版）は、会話記録から推定
    if not any(l['sys'] == 'Claude' for l in out):
        try:
            import claude_usage
            out += claude_usage.estimate()
        except Exception: pass
    return out

def claude_tasks(now):
    return sum(1 for d in TASKS for p in glob.glob(os.path.join(d, '*.output')) if now - mtime(p) < 90)

def build():
    now = time.time(); events = []; projs = []; live = []
    for key, short, title, rel in PROJECTS:
        base = os.path.join(ROOT, rel)
        rows = []
        for lid, name in lesson_ids(base):
            r = lesson_state(base, lid, now, events, short); r['name'] = name; rows.append(r)
            if r['doing']: live.append(dict(p=short, id=lid, doing=r['doing'], line=r['live']))
        integ = key == 'fe' or os.path.exists(os.path.join(ROOT, 'Resources', f'{key}_lessons.json'))
        if rows: projs.append(dict(key=key, short=short, title=title, rows=rows, integrated=integ))
    codex_active = len(live); limit = any(r['limited'] for p in projs for r in p['rows'])
    gh_active = any(r.get('status') != 'completed' for r in SLOW['gh'])
    for r in SLOW['gh']:
        try:
            t = datetime.strptime(r['createdAt'], '%Y-%m-%dT%H:%M:%SZ').timestamp() + 9 * 3600
            if now - t < 8 * 3600:
                name = {'build-check': 'テスト', 'release-testflight': 'TestFlight'}.get(r.get('workflowName', ''), r.get('workflowName', ''))
                res = {'success': '成功', 'failure': '失敗', 'cancelled': '中止'}.get(r.get('conclusion') or '', '実行中')
                events.append([t, 'GitHub', f'{name} {res}'])
        except Exception: pass
    for t, m in SLOW['app_log']: events.append([t, 'Claude', f'記録: {m[:56]}'])
    for t, m in SLOW['web_log']: events.append([t, 'Web', f'公開: {m[:56]}'])
    train = os.path.join(WEB, 'shikakunote/app/train_aws_tasks.js')
    tr_n = len(re.findall(r'\bid:\s*["\']', read(train))) if mtime(train) else 0
    if mtime(train) and now - mtime(train) < 8 * 3600: events.append([mtime(train), 'Sonnet', f'AWS操作トレーニング 更新（お題 {tr_n}）'])
    events.sort(key=lambda x: -x[0])
    allrows = [r for p in projs for r in p['rows']]
    cl = claude_tasks(now)
    web_on = bool(SLOW['web_log']) and now - SLOW['web_log'][0][0] < 600
    nodes = [
        dict(k='codex', label='Codex', sub=f'稼働 {codex_active}' if codex_active else ('利用枠切れ' if limit else '待機'), on=codex_active > 0, warn=limit and not codex_active, n=codex_active),
        dict(k='gemini', label='Gemini', sub='相談・調査' if SLOW['gemini'] else '待機', on=SLOW['gemini'] > 0, n=SLOW['gemini']),
        dict(k='sonnet', label='Sonnet', sub=f'稼働 {cl}' if cl else '待機', on=cl > 0, n=cl),
        dict(k='github', label='GitHub', sub='ビルド中' if gh_active else '待機', on=gh_active, n=int(gh_active)),
        dict(k='web', label='Web', sub='公開直後' if web_on else '待機', on=web_on, n=int(web_on)),
    ]
    return dict(ts=now, total=sum(r['st'] for r in allrows) / (5 * len(allrows)) * 100 if allrows else 0,
                done=sum(r['st'] == 5 for r in allrows), n=len(allrows), codex_active=codex_active, train_n=tr_n,
                limit=limit, limits=SLOW['limits'], nodes=nodes, projs=projs, events=events[:18], live=live)

def once():
    tmp = os.path.join(D, 'status.tmp')
    with open(tmp, 'w', encoding='utf-8') as f: json.dump(build(), f, ensure_ascii=False)
    os.replace(tmp, os.path.join(D, 'status.json'))

if __name__ == '__main__':
    if '--loop' in sys.argv:
        threading.Thread(target=slow_loop, daemon=True).start(); time.sleep(1)
        while True:
            try: once()
            except Exception as ex: print('error', ex, flush=True)
            time.sleep(2)
    else:
        once()
