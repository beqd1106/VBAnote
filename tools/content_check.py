# 資格データ（Resources/*.json）の整合チェック。GitHub Actions（content-check）と手元の両方で使う。
#   python -I tools/content_check.py            … 壊れていれば終了コード1
#   python -I tools/content_check.py --web DIR  … Web 版のデータ（DIR/data）と中身が同じかも確かめる
# 「答えばれ」の機械スキャン（design/*/scan.py）は誤検出があるので、件数を報告するだけで失敗にはしない。
import glob, json, os, sys
try: sys.stdout.reconfigure(encoding='utf-8')  # type: ignore[attr-defined]
except Exception: pass
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); R = os.path.join(ROOT, 'Resources')
err, rows = [], []
def load(p):
    try: return json.load(open(p, encoding='utf-8'))
    except Exception as e: err.append(f'{os.path.basename(p)}: JSONとして読めない（{e}）'); return None
exams = load(os.path.join(R, 'exams.json')) or []
for ex in exams:
    k = ex['key']; f = lambda n: os.path.join(R, f'{k}_{n}.json')
    if not os.path.exists(f('questions')): continue  # 外部データの資格はスキップ
    qs, ls, hs = load(f('questions')) or [], load(f('lessons')) or [], load(f('hints')) or {}
    ids = [q['id'] for q in qs]; qset = set(ids)
    if len(ids) != len(qset): err.append(f'{k}: 問題IDが重複 {len(ids) - len(qset)} 件')
    for q in qs:
        n = len(q.get('choices', []))
        if n < 2: err.append(f'{k} {q["id"]}: 選択肢が足りない')
        if not q.get('correctAnswers') or any(not (0 <= i < n) for i in q['correctAnswers']): err.append(f'{k} {q["id"]}: 正解の番号が範囲外')
        if len(set(q.get('choices', []))) != n: err.append(f'{k} {q["id"]}: 同じ選択肢がある')
        if not q.get('explanation'): err.append(f'{k} {q["id"]}: 解説がない')
        # アプリ（Swift の Decodable）が読める型か。違うとその資格を開いた時点で落ちる
        for fld, typ in (('choices', list), ('correctAnswers', list), ('tags', list), ('wrongChoiceExplanations', dict), ('question', str), ('explanation', str), ('service', str), ('difficulty', int)):
            if fld in q and q[fld] is not None and not isinstance(q[fld], typ): err.append(f'{k} {q["id"]}: {fld} の型が違う（{type(q[fld]).__name__}）')
        if q['id'] not in hs: err.append(f'{k} {q["id"]}: ヒントがない')
    used = set()
    for l in ls:
        for key in ('basicQuizIds', 'quizIds', 'challengeQuizIds', 'drillQuizIds'):
            for i in l.get(key) or []:
                if i not in qset: err.append(f'{k} {l["id"]}: {key} に存在しない問題 {i}')
                used.add(i)
    if ex.get('questionCount') not in (None, len(qs)): err.append(f'{k}: exams.json の問題数 {ex.get("questionCount")} と実数 {len(qs)} が違う')
    if ex.get('lessonCount') not in (None, len(ls)): err.append(f'{k}: exams.json のレッスン数 {ex.get("lessonCount")} と実数 {len(ls)} が違う')
    rows.append((k, ex.get('examShortName', k), len(ls), len(qs), len(qset - used)))
if '--web' in sys.argv:
    W = os.path.join(sys.argv[sys.argv.index('--web') + 1], 'data')
    for p in glob.glob(os.path.join(R, '*.json')):
        w = os.path.join(W, os.path.basename(p))
        if os.path.exists(w) and load(p) != load(w): err.append(f'{os.path.basename(p)}: アプリと Web のデータが違う')
lines = ['## 資格データの点検', '', '| 資格 | レッスン | 問題 | どのレッスンにも入っていない問題 |', '|---|---:|---:|---:|']
lines += [f'| {n}（{k}） | {a} | {b} | {c} |' for k, n, a, b, c in rows]
lines += ['', f'**合計** レッスン {sum(r[2] for r in rows)} ・ 問題 {sum(r[3] for r in rows)}', '']
lines += ([f'### 問題 {len(err)} 件'] + [f'- {e}' for e in err[:200]]) if err else ['### 問題なし']
out = '\n'.join(lines); print(out)
if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8').write(out + '\n')
sys.exit(1 if err else 0)
