import json, os, glob, collections
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..', 'Resources')
held = json.load(open(os.path.join(D, 'held.json'), encoding='utf-8'))
src = {}
for f in glob.glob(os.path.join(R, '*_questions.json')):
    k = os.path.basename(f).split('_')[0]
    for q in json.load(open(f, encoding='utf-8')): src[(k, q['id'])] = q
HEAD = """あなたは資格問題集の校正担当です。日本語で答えてください。ファイルは編集しないでください。
以下は「選択肢の見た目や言葉だけで正解が分かってしまう」として直し案が出たが、自動検査で保留になった問題です。◎が正解。
それぞれについて、最終の直し案を出すか、直す必要がない（実は答えがばれていない）なら skip にしてください。

# 決まり
- 正解の番号と意味は変えない。正解の文は、括弧書きを消す・語尾をそろえる程度にとどめ、言い換えは最小限にする（意味がずれる言い換えは禁止）。
- 誤答の中身を差し替えたら、その誤答の「なぜ違うか」1文を必ず wrong に書く。言い回しを少し変えただけで今の×の理由がそのまま通じるなら、元の文に近いままにして wrong は不要。
- 新しい誤答に「必ず」「常に」「すべて」「一切」「自動的に」「〜だけで」「完全に」などの言い切りを使わない（それだけで誤りと分かるため）。
- 誤答は同じ分野でまぎらわしいが確実に間違いと言えるものに。別の正解を生まない。長さは全選択肢でだいたいそろえる。
- 選択肢の数は変えない。◎や番号は付けない。

# 出力形式（1件1行のJSONだけ）
直すとき: {"id":"<id>","type":"A|B|C|D","why":"<40字以内>","choices":[...全選択肢を元の順で...],"wrong":{"<0始まりの誤答番号>":"<なぜ違うか>"}}
直さないとき: {"id":"<id>","skip":true}
（問題文も変えるときだけ "question" を足す）
"""
by = collections.defaultdict(list)
for h in held: by[h['exam']].append(h)
jobs = []
for k, lst in by.items():
    for b in range(0, len(lst), 40):
        jid = f'{k}_2nd{b//40}'; jobs.append(jid); out = [HEAD, '\n# 問題\n']
        for h in lst[b:b+40]:
            q = src[(k, h['id'])]
            out.append(f"## {h['id']}\n問題: {q['question']}")
            for i, c in enumerate(q['choices']): out.append(f"{i+1}. {'◎' if i in q['correctAnswers'] else ''}{c}")
            out.append('今の×の理由: ' + json.dumps(q.get('wrongChoiceExplanations') or {}, ensure_ascii=False) + '（番号は0始まり）')
            out.append('解説: ' + (q.get('explanation') or '')[:220])
            out.append('前回の直し案: ' + json.dumps(h['after'], ensure_ascii=False) + ' / 前回の×の理由: ' + json.dumps({str(k2): v for k2, v in h['wrong'].items()}, ensure_ascii=False))
            out.append('保留理由: ' + ' / '.join(h['errs']) + '\n')
        open(os.path.join(D, 'jobs2', f'req_{jid}.md'), 'w', encoding='utf-8').write('\n'.join(out))
open(os.path.join(D, 'jobs2', 'jobs.txt'), 'w', newline='\n').write('\n'.join(jobs) + '\n')
print(jobs)
