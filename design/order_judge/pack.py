"""カードの順番どおりに読んで、各問題がその時点までのカードだけで解けるかを採点させる依頼文を作る。"""
import json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[2]/'Resources'
def pack(exam,lid):
    qs={q['id']:q for q in json.load(open(R/f'{exam}_questions.json',encoding='utf-8'))}
    cd=json.load(open(R/f'{exam}_cards.json',encoding='utf-8'))[lid]
    L=[f'# 採点：{exam}/{lid}','',
    'あなたは、この資格をまったく知らない初学者の採点係です。下のカードを上から順に読み、【問題】が出てきた時点で、',
    'それまでに読んだカード（【カード】番号がその問題より小さいもの）の知識だけで正解を選べるかを判定します。',
    '一般常識・日本語の読解・問題文から分かることは使ってよい。試験の専門知識・用語の意味・数値・手順・サービス名は、前のカードに書かれていないと使えません。',
    '正解がその後のカードで初めて説明される場合や、どこにも書かれていない場合は「解けない」です。',
    '迷ったら厳しめに判定してください。ファイルは読まず、この文面だけで答えてください。','']
    n=0
    for ui,u in enumerate(cd['units']):
        L.append(f'## 区切り{ui+1}：{u["title"]}')
        for k in u['cards']:
            n+=1
            if k['t']=='point': L.append(f'【カード{n}】{k["head"]}：{k["body"]}'+(f'（例：{k["ex"]}）' if k.get('ex') else ''))
            elif k['q'] in qs:
                q=qs[k['q']]
                ch=' / '.join(f'{j+1}.{c}' for j,c in enumerate(q['choices']))
                L.append(f'【カード{n}・問題 {q["id"]}】{q["question"]}　選択肢：{ch}　正解：{",".join(str(j+1) for j in q["correctAnswers"])}')
    L+=['','## 出力','JSONだけを出力。解けない問題だけを並べる（全部解けるなら []）。',
    '[{"q":"問題ID","need":[根拠になるカード番号（その問題より後ろ）],"missing":"足りない知識を一文で（どのカードにも無い場合）"}]',
    'need は、その問題を解くのに必要な知識が書かれた、問題より後ろのカード番号。どこにも無ければ [] にして missing を書く。']
    return '\n'.join(L)
if __name__=='__main__':
    print(pack(sys.argv[1],sys.argv[2]))
