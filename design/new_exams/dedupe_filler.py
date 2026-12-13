# 解説・×の理由に機械的に付け足された「使い回しの定型文」を取り除く（2026-12-14）
#   python -I dedupe_filler.py saa          … 件数を表示するだけ
#   python -I dedupe_filler.py saa --write  … out/*.json を書き換える（そのあと integrate.py --write で反映）
# 規則：1レッスンの中で3問以上の解説・×の理由に出てくる同じ文（12字以上）を消す。
#       1文目は中身の説明なので残し、2文目以降の定型文だけ消す。
#       ただし消すと空になる・短くなりすぎる（解説40字未満・×の理由10字未満）ときは残して一覧に出す。
#       「〜です この要件で…」のように句点が抜けて定型文がくっついた形も、句点を補ってから判定する。
import json, glob, os, re, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
ex = sys.argv[1]; WRITE = '--write' in sys.argv

def fix_space(t):  # 「です この要件」→「です。この要件」
    return re.sub(r'(です|ます|ません|でした)[ 　]+(?=\S)', r'\1。', t)
def sents(t): return [x.strip() for x in re.split(r'(?<=。)', t) if x.strip()]

tot_rm = 0; kept = []; short = []
for p in sorted(glob.glob(os.path.join(D, ex, 'out', 'l-*.json'))):
    d = json.load(open(p, encoding='utf-8')); lid = os.path.basename(p)[:-5]
    Q = d['questions']
    for q in Q:
        q['explanation'] = fix_space(q.get('explanation', ''))
        q['wrongChoiceExplanations'] = {k: fix_space(v) for k, v in (q.get('wrongChoiceExplanations') or {}).items()}
    cnt = collections.Counter()
    for q in Q:
        seen = set()
        for t in list(q['wrongChoiceExplanations'].values()) + [q['explanation']]:
            for x in sents(t):
                if len(x) >= 12 and x not in seen: seen.add(x); cnt[x] += 1
    rep = {x for x, n in cnt.items() if n >= 3}
    rm = 0
    def clean(t, minlen):
        global rm
        ss = sents(t); keep = ss[:1] + [x for x in ss[1:] if x not in rep]  # 1文目（中身の説明）は残す
        if len(''.join(keep)) < minlen: return t, False
        rm += len(ss) - len(keep)
        return ''.join(keep), True
    for q in Q:
        q['explanation'], ok = clean(q['explanation'], 40)
        if not ok and any(x in rep for x in sents(q['explanation'])): kept.append((lid, q['id'], '解説'))
        for k, v in list(q['wrongChoiceExplanations'].items()):
            nv, ok = clean(v, 10)
            q['wrongChoiceExplanations'][k] = nv
            if not ok and any(x in rep for x in sents(v)): kept.append((lid, q['id'], f'×{k}'))
        if len(q['explanation']) < 60: short.append((lid, q['id'], len(q['explanation'])))
    tot_rm += rm
    print(f'{lid}: 定型文 {len(rep)} 種類・{rm} 文を削除')
    if WRITE:
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(p, 'a', encoding='utf-8').write('\n')
print(f'合計 {tot_rm} 文を削除。消すと短すぎるため残した箇所 {len(kept)}。解説が60字未満の問題 {len(short)}')
for x in kept[:15]: print('  残した:', x)
json.dump({'kept': kept, 'short': short}, open(os.path.join(D, ex, f'_dedupe_{os.path.basename(ex)}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
