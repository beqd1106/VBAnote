import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from add_pack import pack,apply,R,WEB
H=Path(__file__).parent;O=H/'out_add';O.mkdir(exist_ok=True)
jobs=[]
for f in sorted((H/'out_after').glob('*.json')):
    fl=json.loads(f.read_text(encoding='utf-8'))
    if fl: e,l=f.stem.split('__');jobs.append((e,l,fl))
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
        except Exception as ex: err=str(ex)+r.stderr.decode('utf-8','ignore')[-200:]
    print('FAIL',e,l,err,flush=True)
if '--apply' in sys.argv:
    by={}
    for f in sorted(O.glob('*.json')):
        e,l=f.stem.split('__');by.setdefault(e,[]).append((l,json.loads(f.read_text(encoding='utf-8'))))
    n=0
    for e,ls in by.items():
        cards=json.load(open(R/f'{e}_cards.json',encoding='utf-8'))
        for l,adds in ls: apply(e,l,adds,cards);n+=len(adds)
        s=json.dumps(cards,ensure_ascii=False,separators=(',',':'))
        (R/f'{e}_cards.json').write_text(s,encoding='utf-8');(WEB/f'{e}_cards.json').write_text(s,encoding='utf-8')
    print('added',n)
else:
    with ThreadPoolExecutor(5) as ex: list(ex.map(run,jobs))
    print('DONE',len(list(O.glob('*.json'))),'/',len(jobs))
