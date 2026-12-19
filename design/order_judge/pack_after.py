"""カードを全部読んだあとに解く問題（カードの間に出てこない、そのレッスンの問題）が、カードだけで解けるかの採点依頼。"""
import json,sys
from pack import R
def pack(exam,lid):
    qs={q['id']:q for q in json.load(open(R/f'{exam}_questions.json',encoding='utf-8'))}
    l=[x for x in json.load(open(R/f'{exam}_lessons.json',encoding='utf-8')) if x['id']==lid][0]
    cd=json.load(open(R/f'{exam}_cards.json',encoding='utf-8'))[lid]
    inside={k['q'] for u in cd['units'] for k in u['cards'] if k['t']=='quiz'}
    ids=[]
    for f in ['basicQuizIds','quizIds','drillQuizIds','challengeQuizIds']:
        for i in l.get(f) or []:
            if i in qs and i not in inside and i not in ids: ids.append(i)
    if not ids: return None
    L=[f'# 採点：{exam}/{lid}（カードを読み終えたあとに解く問題）','',
    'あなたは、この資格をまったく知らない初学者の採点係です。下のカードを全部読んだあと、【問題】を解きます。',
    'カードに書かれた知識だけで正解を選べるかを判定してください。一般常識・日本語の読解・問題文から分かることは使ってよい。',
    '試験の専門知識・用語の意味・数値・手順・サービス名は、カードに書かれていないと使えません。計算問題は、カードの方法で計算できれば解けるとします。',
    '迷ったら厳しめに判定してください。ファイルは読まず、この文面だけで答えてください。','','## カード']
    n=0
    for ui,u in enumerate(cd['units']):
        for k in u['cards']:
            if k['t']=='point':
                n+=1;L.append(f'【カード{n}】{k["head"]}：{k["body"]}'+(f'（例：{k["ex"]}）' if k.get('ex') else ''))
    L.append('');L.append('## 問題')
    for i in ids:
        q=qs[i];ch=' / '.join(f'{j+1}.{c}' for j,c in enumerate(q['choices']))
        L.append(f'【問題 {i}】{q["question"]}　選択肢：{ch}　正解：{",".join(str(j+1) for j in q["correctAnswers"])}')
    L+=['','## 出力','JSONだけを出力。解けない問題だけを並べる（全部解けるなら []）。',
    '[{"q":"問題ID","missing":"足りない知識を一文で（カードに足すべき事実）"}]']
    return '\n'.join(L)
