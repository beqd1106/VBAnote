import json, glob, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..', 'Resources')
ex = {e['key']: e for e in json.load(open(os.path.join(R, 'exams.json'), encoding='utf-8'))}
fl = {(k, x['id']): x['reasons'] for k, v in json.load(open(os.path.join(D, 'flagged.json'), encoding='utf-8')).items() for x in v}
HEAD = open(os.path.join(D, 'prompt_head.md'), encoding='utf-8').read(); jobs = []
for f in sorted(glob.glob(os.path.join(R, '*_questions.json'))):
    k = os.path.basename(f).split('_')[0]; qs = json.load(open(f, encoding='utf-8'))
    hints = json.load(open(os.path.join(R, f'{k}_hints.json'), encoding='utf-8'))
    for b in range(0, len(qs), 100):
        jid = f'{k}_{b//100:02d}'; jobs.append(jid); out = [HEAD.replace('{EXAM}', ex[k].get('examFullName') or k), '\n# 問題\n']
        for q in qs[b:b+100]:
            out.append(f"## {q['id']}" + (f"  〔機械チェック: {' / '.join(fl[(k, q['id'])])}〕" if (k, q['id']) in fl else ''))
            out.append('問題: ' + q['question'])
            for i, c in enumerate(q['choices']): out.append(f"{i+1}. {'◎' if i in q['correctAnswers'] else ''}{c}")
            out.append('1段目: ' + hints.get(q['id'], '（なし）'))
            for j, r in sorted((q.get('wrongChoiceExplanations') or {}).items()): out.append(f'×{int(j)+1}: {r}')
            out.append('')
        open(os.path.join(D, 'jobs', f'req_{jid}.md'), 'w', encoding='utf-8').write('\n'.join(out))
open(os.path.join(D, 'jobs', 'jobs.txt'), 'w', newline='\n').write('\n'.join(jobs) + '\n')
print(len(jobs))
