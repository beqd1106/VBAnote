"""同じ問題の×の理由どうしで、後ろの部分（「〜ますが、〇〇を比べます。」の〇〇）が同じになっている問題を探す。"""
import json,sys,os,re
def common_tail(a,b):
    n=0
    while n<min(len(a),len(b)) and a[-1-n]==b[-1-n]: n+=1
    return a[len(a)-n:]
def bad(q):
    ex=q.get('wrongChoiceExplanations') or {}
    ex=[t for t in (ex.values() if isinstance(ex,dict) else ex) if t]
    out=[]
    for i in range(len(ex)):
        for j in range(i+1,len(ex)):
            t=common_tail(ex[i],ex[j])
            # 読点のあとの節がまるごと同じ（「〜ますが、〇〇。」の〇〇が同じ）で、12字以上
            k=t.find('、')
            if k>=0 and len(t)-k-1>=12 and t[k+1:].count('。')<=1 and ex[i][len(ex[i])-len(t)+k]=='、': out.append(t[k+1:])
    return max(out,key=len) if out else ''
def load(p):
    d=json.load(open(p,encoding='utf-8'))
    if isinstance(d,dict) and 'questions' in d: return d['questions']
    return d if isinstance(d,list) else []
if __name__=='__main__':
    tot=0
    for p in sys.argv[1:]:
        r=[(q['id'],bad(q)) for q in load(p)];r=[x for x in r if x[1]]
        if r: tot+=len(r);print(os.path.basename(p),len(r),r[0])
    print('合計',tot)
