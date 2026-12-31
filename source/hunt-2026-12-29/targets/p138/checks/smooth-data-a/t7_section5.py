# (13.6), (5.3), (5.5)/(5.8), A_n subset Lambda_n^c, (6.2 a), Lemma 6.3(a) sum: random L, extreme s with (13.4); log2 arithmetic
import mpmath as mp, random, bisect
mp.mp.dps=50
from importlib import util
src=open('t5_lemma53.py').read().split("nv=0; cnt=0;")[0]
exec(src)
random.seed(23)
bad=0; cnt=0; mins=dict(act=mp.inf,nact=mp.inf,all0=mp.inf,cl=mp.inf,clq=mp.inf,s55=mp.inf,incl=mp.inf)
for trial in range(1500):
    al=mp.mpf(random.choice([0,0.3,0.5,0.8,0.9])); Cs=M0*mp.mpf(random.choice([1,1,10,1000]))
    m0=mp.floor(mp.mpf(10)**random.uniform(9.5,30))
    k=random.choice([0,1,5,50,500]); mn=m0
    for _ in range(k): mn=mp.ceil(mn*1001/1000)
    mn1=mp.ceil(mn*1001/1000)
    lA=-(mp.mpf('0.99')*m0+random.choice([2,2.3,2.7,3]))
    lY=3*mn/q; lY1=3*mn1/q; L=randL(Cs,al,3*lY1*ln2)
    labar=lambda lw: lA-L.val(lw*ln2)/ln2
    # border of A_n in log2<j>
    def border(f):
        lo=mp.mpf(0);hi=lY1
        if not f(lo): return lo
        for _ in range(120):
            mid=(lo+hi)/2
            if f(mid): lo=mid
            else: hi=mid
        return lo
    bA=border(lambda x: labar(x)>=-mp.mpf('0.99')*mn); bC=border(lambda x: labar(x)>=-(mp.mpf('1.2')+g)*mn-q*x)
    pts=[mp.mpf(0),lY,lY1]+[b*mp.mpf(f) for b in (bA,bC) for f in (0.3,0.9,0.999,0.9999999,1,1.0000001,1.001,1.1,3)]+[lY1*mp.mpf(random.random()) for _ in range(5)]+[lY*(1+mp.mpf(10)**-9)]
    for lw in pts:
        for x in (0,0.01,0.5,0.99,1):
            ls=(eps*lA-mp.mpf('1.1')*lw)*(1-mp.mpf(x))+(-eps*lA+mp.mpf('0.1')*lw)*mp.mpf(x)
            la=labar(lw)+ls; act=labar(lw)>=-mp.mpf('0.99')*mn; close=la>=-(mp.mpf('1.2')+g)*mn-q*lw
            cnt+=1
            T=[]
            if act:
                T.append(('act',la+mp.mpf('0.99002')*mn)); T.append(('incl',la+(mp.mpf('1.2')+g)*mn+q*lw))
            elif lw<=lY1: T.append(('nact',-mp.mpf('0.98999')*mn-la))
            T.append(('all0',-mp.mpf('0.98999')*m0-la))
            if close:
                T.append(('cl',min(mp.mpf('1.3')*mn/M0,lY/8)-lw)); T.append(('clq',2*mp.mpf(10)**-7*mn-q*lw))
            if lw>lY: T.append(('s55',-M0/2*lw-(la+mp.mpf('0.9')*mn+q/2*lw)))
            for (nme,v) in T:
                mins[nme]=min(mins[nme],v/mn)
                if v<0: bad+=1
print("points:",cnt,"violations:",bad); print({k:mp.nstr(v,4) for k,v in mins.items()})
