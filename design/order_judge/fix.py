"""採点結果（out/*.json）を読み、後ろのカードで初めて教わる問題を、そのカードの直後へ動かす。
どこにも書かれていない問題は missing.json に出す（カードを書き足す）。iOS と Web の両方の cards.json を書き換える。"""
import json,sys
from pathlib import Path
from pack import R
H=Path(__file__).parent
WEB=Path(r'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data')
moved=0;missing=[];log=[]
for f in sorted(R.glob('*_cards.json')):
    e=f.name[:-11]
    cards=json.load(open(f,encoding='utf-8'));ch=False
    for lid,cd in cards.items():
        o=H/'out'/f'{e}__{lid}.json'
        if not o.exists(): continue
        flags=json.loads(o.read_text(encoding='utf-8'))
        if not flags: continue
        flat=[(ui,k) for ui,u in enumerate(cd['units']) for k in u['cards']]
        pos={k['q']:i for i,(ui,k) in enumerate(flat) if k['t']=='quiz'}
        target={}
        for x in flags:
            q=x.get('q')
            if q not in pos: continue
            need=[n-1 for n in x.get('need') or [] if isinstance(n,int) and 0<n<=len(flat)]
            need=[n for n in need if flat[n][1]['t']=='point']
            if not need: missing.append(dict(exam=e,l=lid,q=q,missing=x.get('missing',''))); continue
            t=max(need)
            if t>pos[q]: target[q]=t
        if not target: continue
        # 並べ直し：動かす問題を抜き、根拠カードの直後（同じ位置なら元の順）に入れる
        keep=[(i,ui,k) for i,(ui,k) in enumerate(flat) if not (k['t']=='quiz' and k['q'] in target)]
        out=[]
        for i,ui,k in keep:
            out.append((ui,k))
            for q in sorted([q for q,t in target.items() if t==i],key=lambda q:pos[q]):
                out.append((ui,next(k2 for _,k2 in flat if k2.get('q')==q)))
                log.append(f'{e}/{lid} {q}: {pos[q]+1}→{i+1}の後');moved+=1
        assert len(out)==len(flat)
        for u in cd['units']: u['cards']=[]
        for ui,k in out: cd['units'][ui]['cards'].append(k)
        ch=True
    if ch and '--write' in sys.argv:
        s=json.dumps(cards,ensure_ascii=False,separators=(',',':'))
        f.write_text(s,encoding='utf-8')
        (WEB/f.name).write_text(s,encoding='utf-8')
print('moved',moved,'missing',len(missing))
(H/'missing.json').write_text(json.dumps(missing,ensure_ascii=False,indent=1),encoding='utf-8')
(H/'moved.log').write_text('\n'.join(log),encoding='utf-8')
