"""試験ごと（引数: 試験キー 作業フォルダ）：カードの後に解く問題で足りない知識をカードに足す（Codex）→ 元データ（g2024/out と base）に反映。
   python g_add.py        … 足すカードを作る
   python g_add.py --apply … g2024 の元データに書き込む（このあと g2024/integrate.py --write）"""
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from add_pack import pack,apply
H=Path(__file__).parent;O=H/'out_add';EX=sys.argv[1];G=H.parent/'new_exams'/sys.argv[2]
jobs=[]
ls=sorted({f.stem.split('__')[1] for d in ('out','out_after') for f in (H/d).glob(f'{EX}__*.json')})
for l in ls:
    fl=[]
    for d in ('out','out_after'):
        f=H/d/f'{EX}__{l}.json'
        if f.exists(): fl+=[x for x in json.loads(f.read_text(encoding='utf-8')) if x.get('missing')]
    if fl: jobs.append((EX,l,fl))
def run(j):
    e,l,fl=j;o=O/f'{e}__{l}.json'
    if o.exists(): return
    p=O/f'{e}__{l}.md';p.write_text(pack(e,l,fl),encoding='utf-8')
    for _ in range(2):
        with open(p,'rb') as fi:
            r=subprocess.run(['codex','exec','-s','read-only','--skip-git-repo-check','-o',str(O/f'{e}__{l}.raw'),'-'],stdin=fi,capture_output=True,shell=True)
        try:
            t=(O/f'{e}__{l}.raw').read_text(encoding='utf-8').strip();t=t[t.index('['):t.rindex(']')+1]
            a=json.loads(t);assert all({'after','head','body'}<=set(x) for x in a)
            o.write_text(t,encoding='utf-8');p.unlink();return
        except Exception as ex: err=str(ex)
    print('FAIL',l,err,flush=True)
if '--apply' in sys.argv:
    base=G/'base'/f'{EX}_cards.json';bc=json.load(open(base,encoding='utf-8'));n=0
    for f in sorted(O.glob(f'{EX}__*.json')):
        l=f.stem.split('__')[1];adds=json.loads(f.read_text(encoding='utf-8'))
        op=G/'out'/f'{l}.json'
        if op.exists():
            d=json.load(open(op,encoding='utf-8'));cards={l:d['cards']};apply(EX,l,adds,cards);d['cards']=cards[l]
            json.dump(d,open(op,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
        else: apply(EX,l,adds,bc)
        n+=len(adds)
    base.write_text(json.dumps(bc,ensure_ascii=False,separators=(',',':')),encoding='utf-8');print('added',n)
else:
    with ThreadPoolExecutor(5) as ex: list(ex.map(run,jobs))
    print('DONE',len(list(O.glob(f'{EX}__*.json'))),'/',len(jobs))
