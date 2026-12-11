# 全問を120問ずつに分けて Codex への依頼文を作る
import json, glob, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..', 'Resources')
ex = {e['key']: e for e in json.load(open(os.path.join(R, 'exams.json'), encoding='utf-8'))} if True else {}
flag = json.load(open(os.path.join(D, 'flagged.json'), encoding='utf-8'))
fl = {x['id']: x['reasons'] for v in flag.values() for x in v}
HEAD = open(os.path.join(D, 'prompt_head.md'), encoding='utf-8').read()
jobs = []
for f in sorted(glob.glob(os.path.join(R, '*_questions.json'))):
    key = os.path.basename(f).split('_')[0]
    qs = json.load(open(f, encoding='utf-8'))
    name = ex.get(key, {}).get('examFullName', key)
    for b in range(0, len(qs), 120):
        jid = f'{key}_{b//120:02d}'; jobs.append(jid)
        body = [HEAD.replace('{EXAM}', str(name)), '\n# 問題データ\n']
        for q in qs[b:b+120]:
            body.append(f"## {q['id']}" + (f"  〔機械チェック: {' / '.join(fl[q['id']])}〕" if q['id'] in fl else ''))
            body.append('問題: ' + q['question'])
            for i, c in enumerate(q['choices']):
                body.append(f"{i+1}. {'◎' if i in q['correctAnswers'] else ''}{c}")
            body.append('解説: ' + (q.get('explanation') or '')[:220])
            body.append('')
        open(os.path.join(D, 'jobs', f'req_{jid}.md'), 'w', encoding='utf-8').write('\n'.join(body))
open(os.path.join(D, 'jobs', 'jobs.txt'), 'w').write('\n'.join(jobs) + '\n')
print(len(jobs))
