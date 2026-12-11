# ヒント（1段目の文・2段目の×の理由）が答えをばらしていないかの機械チェック
import json, glob, os, re, collections
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..', 'Resources')
P = re.compile(r'[（(][^（）()]*[)）]')
def core(s): return re.sub(r'^(AWS|Amazon)\s*', '', P.sub('', s)).strip()
def inner(s): return [m.strip('（）()') for m in P.findall(s)]
out = collections.defaultdict(list); cnt = collections.Counter()
for f in sorted(glob.glob(os.path.join(R, '*_questions.json'))):
    k = os.path.basename(f).split('_')[0]
    hints = json.load(open(os.path.join(R, f'{k}_hints.json'), encoding='utf-8'))
    for q in json.load(open(f, encoding='utf-8')):
        ca = q['correctAnswers']; ch = q['choices']; wrong = [ch[i] for i in range(len(ch)) if i not in ca]
        terms = []
        for i in ca:
            terms += [t for t in [core(ch[i])] + inner(ch[i]) if len(t) >= 2]
        # 英字の略語（SCP、ELB など）
        for i in ca: terms += re.findall(r'[A-Z][A-Za-z0-9]{1,}', ch[i])
        terms = [t for t in set(terms) if not any(t in w for w in wrong) and t not in q['question']]
        h = hints.get(q['id'], ''); rs = []
        if any(t in h for t in terms): rs.append('1段目に正解の語')
        if '括弧' in h: rs.append('1段目が括弧に触れる（今は括弧を消した）')
        for j, r in (q.get('wrongChoiceExplanations') or {}).items():
            if any(t in r for t in terms): rs.append(f'×理由{int(j)+1}に正解の語'); break
        cnt[k] += 1
        if rs: out[k].append({'id': q['id'], 'reasons': rs})
json.dump(out, open(os.path.join(D, 'flagged.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in out.items()}, sum(len(v) for v in out.values()))
print(collections.Counter(r.split('理由')[0] if '×' in r else r for v in out.values() for x in v for r in x['reasons']))
