import json, os
here=os.path.dirname(os.path.abspath(__file__))
g={}
for f in ['part1.py','part2.py','part3.py']:
    p=os.path.join(here,f)
    if os.path.exists(p): exec(open(p,encoding='utf-8').read(), g)
out=os.path.join(here,'..','l-al2.json')
json.dump({"lessonId":"l-al2","questions":g['Q'],"hints":g['H']},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(g['Q']),'問を書き出し')
