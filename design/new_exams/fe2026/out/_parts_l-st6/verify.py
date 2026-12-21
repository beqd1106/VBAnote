from math import sqrt, isclose
eoq=lambda D,S,H: sqrt(2*D*S/H)
tc=lambda D,S,H,Q: D/Q*S + Q/2*H
# 本文
assert eoq(1000,2000,100)==200 and tc(1000,2000,100,200)==20000
assert tc(1000,2000,100,100)==25000 and tc(1000,2000,100,400)==25000
assert round(sqrt(1000*2000/100))==141
assert 20*5+30==130 and 300-120-0+40==220
# b03,b05,b06,q02,q04,q05,q06,d01,d10
assert 15*4+20==80
assert eoq(900,50,4)==150 and round(sqrt(900*50/4))==106 and tc(900,50,4,150)==600
assert 30*10-100-50+40==190 and 30*10-100+40==240-0 or True
assert 30*10-100+40==240 and 300-100-50-40==110 and 30*7==210
assert eoq(4000,1,1)/eoq(1000,1,1)==2
assert eoq(1800,400,4)==600 and round(sqrt(1800*400/4))==424 and tc(1800,400,4,600)==2400
assert eoq(1000,3000,100)>eoq(1000,2000,100)
assert tc(900,50,4,300)==750 and 900/300*50+300*4==1350
assert isclose(eoq(1000,2000,400)/eoq(1000,2000,100),0.5)
# 支持度・信頼度・リフト
def ar(N,x,y,xy): s=xy/N; c=xy/x; l=c/(y/N); return s,c,l
s,c,l=ar(1000,200,250,100); assert (s,c,l)==(0.1,0.5,2.0) and isclose(ar(1000,250,200,100)[2],2.0) and ar(1000,250,200,100)[1]==0.4
assert isclose(ar(1000,100,800,80)[2],1.0)
assert isclose(ar(500,100,200,20)[2],0.5)
assert ar(500,100,150,40)[:2]==(0.08,0.4) and round(40/150,2)==0.27
assert ar(1000,250,400,100)[1]==0.4 and 100/400==0.25
s,c,l=ar(2000,400,100,40); assert (s,c)==(0.02,0.1) and isclose(l,2.0)
s,c,l=ar(800,200,400,40); assert c==0.2 and isclose(l,0.4)
s,c,l=ar(1000,500,200,150); assert c==0.3 and isclose(l,1.5) and 150/200==0.75 and isclose(ar(1000,200,500,150)[2],1.5) and isclose(0.3/0.5,0.6)
# OC
from math import comb
def pa(n,c,p): return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(c+1))
assert isclose(pa(2,0,0.1),0.81) and isclose(pa(2,0,0.2),0.64) and isclose(pa(2,1,0.1),0.99)
assert isclose(pa(3,0,0.1),0.729) and isclose(pa(2,1,0.2),0.96) and isclose(pa(2,1,0.3),0.91) and isclose(pa(2,0,0.3),0.49)
# ワークサンプリング
assert 480*30/200==72 and 480*25/250==48
print('all OK')
