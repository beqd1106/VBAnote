"""採点で「カードに説明が足りない」と出た問題について、足すカードを書いてもらう依頼文と、その適用。"""
import json,sys
from pathlib import Path
from pack import R
H=Path(__file__).parent
WEB=Path(r'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data')
def pack(exam,lid,flags):
    qs={q['id']:q for q in json.load(open(R/f'{exam}_questions.json',encoding='utf-8'))}
    l=[x for x in json.load(open(R/f'{exam}_lessons.json',encoding='utf-8')) if x['id']==lid][0]
    cd=json.load(open(R/f'{exam}_cards.json',encoding='utf-8'))[lid]
    L=[f'# カードの書き足し：{exam}/{lid}','',
    '資格学習アプリの「カード教材」に、足りない説明を書き足してください。カードだけを読んだ初学者が、下の【解けなかった問題】を解けるようにします。',
    '決まり：',
    '- 1枚に言いたいことは1つ。head は16字以内、body は150字以内、です・ます調。文は1文40字前後まで。',
    '- 書いてよい事実は、下の【長文】【解説】に書かれていることだけ。自分の知識で数値・名前・仕様を足さない。',
    '- 問題文をそのまま写さない。「正解は」「問題で問われる」などメタな言い方もしない。Markdown記号・絵文字は使わない。',
    '- 既存のカードに同じ話題があっても、足りない事実を含む新しいカードとして書く。1問につき1枚を目安に、まとめられるなら1枚で複数問を支えてよい。',
    '- after は、そのカードを置く直前のカード番号（話題が近いカードの後ろ）。',
    'ファイルは読まず、この文面だけで答えてください。','','## 今のカード']
    n=0
    for u in cd['units']:
        L.append(f'### 区切り：{u["title"]}')
        for k in u['cards']:
            n+=1
            L.append(f'【カード{n}】'+(f'{k["head"]}：{k["body"]}' if k['t']=='point' else f'（問題 {k["q"]}）'))
    L+=['','## 長文']+[f'### {s["heading"]}\n{s["body"]}' for s in l.get('sections') or []]
    L+=['','## 解けなかった問題']
    for x in flags:
        q=qs.get(x['q'])
        if not q: continue
        L.append(f'【{q["id"]}】{q["question"]}\n選択肢：'+' / '.join(f'{j+1}.{c}' for j,c in enumerate(q['choices']))+f'\n正解：{",".join(str(j+1) for j in q["correctAnswers"])}\n解説：{q.get("explanation","")}\n足りない知識（採点係の指摘）：{x.get("missing","")}')
    L+=['','## 出力','JSONだけを出力：[{"after":カード番号,"head":"見出し","body":"本文","for":["問題ID",...]}]']
    return '\n'.join(L)
def apply(exam,lid,adds,cards):
    cd=cards[lid];flat=[(ui,k) for ui,u in enumerate(cd['units']) for k in u['cards']]
    ins={}
    for a in adds:
        assert 1<=a['after']<=len(flat) and a['head'] and a['body'] and len(a['body'])<=170,(exam,lid,a)
        ins.setdefault(a['after']-1,[]).append({'t':'point','head':a['head'],'body':a['body']})
    out=[]
    for i,(ui,k) in enumerate(flat):
        out.append((ui,k))
        for c in ins.get(i,[]): out.append((ui,c))
    for u in cd['units']: u['cards']=[]
    for ui,k in out: cd['units'][ui]['cards'].append(k)
