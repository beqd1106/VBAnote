"""G検定だけ：カードの後に解く問題で足りない知識をカードに足す（Codex）→ 元データ（g2024/out と base）に反映。
   python g_add.py        … 足すカードを作る
   python g_add.py --apply … g2024 の元データに書き込む（このあと g2024/integrate.py --write）"""
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from add_pack import pack,apply
H=Path(__file__).parent;O=H/'out_add';G=H.parent/'new_exams'/'g2024'
jobs=[]
for f in sorted((H/'out_after').glob('g__*.json')):
    fl=json.loads(f.read_text(encoding='utf-8'))
    if fl: jobs.append(('g',f.stem.split('__')[1],fl))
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
    base=G/'base'/'g_cards.json';bc=json.load(open(base,encoding='utf-8'));n=0
    for f in sorted(O.glob('g__*.json')):
        l=f.stem.split('__')[1];adds=json.loads(f.read_text(encoding='utf-8'))
        op=G/'out'/f'{l}.json'
        if op.exists():
            d=json.load(open(op,encoding='utf-8'));cards={l:d['cards']};apply('g',l,adds,cards);d['cards']=cards[l]
            json.dump(d,open(op,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
        else: apply('g',l,adds,bc)
        n+=len(adds)
    base.write_text(json.dumps(bc,ensure_ascii=False,separators=(',',':')),encoding='utf-8');print('added',n)
else:
    with ThreadPoolExecutor(5) as ex: list(ex.map(run,jobs))
    print('DONE',len(list(O.glob('g__*.json'))),'/',len(jobs))
