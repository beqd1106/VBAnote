import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from pack import R
from pack_after import pack
H=Path(__file__).parent;O=H/'out_after';O.mkdir(exist_ok=True)
jobs=[]
for f in sorted(R.glob('*_cards.json')):
    e=f.name[:-11]
    for lid in json.load(open(f,encoding='utf-8')): jobs.append((e,lid))
def run(j):
    e,lid=j;o=O/f'{e}__{lid}.json'
    if o.exists(): return
    t0=pack(e,lid)
    if t0 is None: o.write_text('[]',encoding='utf-8'); return
    p=O/f'{e}__{lid}.md';p.write_text(t0,encoding='utf-8')
    for _ in range(2):
        with open(p,'rb') as fi:
            r=subprocess.run(['codex','exec','-s','read-only','--skip-git-repo-check','-o',str(O/f'{e}__{lid}.raw'),'-'],stdin=fi,capture_output=True,shell=True)
        try:
            t=(O/f'{e}__{lid}.raw').read_text(encoding='utf-8').strip()
            t=t[t.index('['):t.rindex(']')+1];json.loads(t);o.write_text(t,encoding='utf-8');p.unlink();return
        except Exception as ex: err=str(ex)+r.stderr.decode('utf-8','ignore')[-300:]
    print('FAIL',e,lid,err,flush=True)
with ThreadPoolExecutor(5) as ex: list(ex.map(run,jobs))
print('DONE',len(list(O.glob('*.json'))),'/',len(jobs))
