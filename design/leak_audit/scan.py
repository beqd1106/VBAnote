# 選択肢から答えが分かってしまう問題を機械的に洗い出す
import json, re, sys, glob, os, collections
R = os.path.join(os.path.dirname(__file__), '..', '..', 'Resources')
PAREN = re.compile(r'[（(]([^（）()]+)[)）]\s*$')
NEG = re.compile(r'(ない|誤って|誤り|不適切|適切でない|正しくない|含まれない|該当しない|当てはまらない|除く|でない)もの|ないのは|誤っている')

def grams(s, n=3):
    s = re.sub(r'[\s、。・「」（）()]', '', s)
    return {s[i:i+n] for i in range(len(s)-n+1)}

def overlap(a, b):
    ga, gb = grams(a), grams(b)
    return len(ga & gb) / len(ga) if ga else 0

out = collections.defaultdict(list)
stats = collections.Counter()
for f in sorted(glob.glob(os.path.join(R, '*_questions.json'))):
    key = os.path.basename(f).split('_')[0]
    for q in json.load(open(f, encoding='utf-8')):
        ch = q['choices']; ca = set(q['correctAnswers']); n = len(ch)
        if n < 2: continue
        stats[key] += 1
        glo = [PAREN.search(c) for c in ch]
        has = [bool(g) for g in glo]
        reasons = []
        # 1 括弧の有無が正解だけ違う
        if len(ca) == 1:
            i = next(iter(ca))
            others = [has[j] for j in range(n) if j != i]
            if others and all(o == others[0] for o in others) and has[i] != others[0]:
                reasons.append('括弧の有無が正解だけ違う')
            # 2 誤答の括弧が同じ文言（「〜の一つ」等）
            og = [glo[j].group(1) for j in range(n) if j != i and glo[j]]
            if len(og) >= 2 and len(set(og)) == 1 and not has[i]:
                reasons.append('誤答の括弧が全部同じ文言')
            if og and any(re.search(r'の一つ|に含まれる|の観点|の柱|の原則の', g) for g in og) and NEG.search(q['question']):
                reasons.append('否定問題で誤答の括弧が「含まれる」と言っている')
            # 3 正解の括弧が問題文とかぶる
            if glo[i]:
                ov = overlap(glo[i].group(1), q['question'])
                if ov >= 0.5: reasons.append(f'正解の括弧が問題文とかぶる({ov:.2f})')
            # 4 正解の選択肢全体が問題文とかぶり、誤答はかぶらない
            ovc = overlap(ch[i], q['question'])
            ovo = max((overlap(ch[j], q['question']) for j in range(n) if j != i), default=0)
            if ovc >= 0.5 and ovo < 0.25: reasons.append(f'正解だけ問題文と同じ言葉({ovc:.2f}/{ovo:.2f})')
            # 5 正解だけ極端に長い
            L = [len(c) for c in ch]; ol = [L[j] for j in range(n) if j != i]
            if L[i] >= 2*max(ol) and L[i] - max(ol) >= 12: reasons.append('正解だけ極端に長い')
        if reasons:
            out[key].append({'id': q['id'], 'reasons': reasons, 'question': q['question'], 'choices': ch, 'correct': sorted(ca)})
summary = {k: len(v) for k, v in out.items()}
rc = collections.Counter(r.split('(')[0] for v in out.values() for x in v for r in x['reasons'])
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'flagged.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('questions', dict(stats)); print('flagged', summary, sum(summary.values())); print(rc)
