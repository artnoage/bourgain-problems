"""a pair of non-real critical points crosses an N-phase (r = 14, q = 3): the integers of the seven classes on both sides.  auditor's code"""
from flow2 import *
from flow import B
from collections import Counter
def pairs(C):
    return [(complex(c[0]),complex(c[1]),complex(c[2])) for c in crit(C) if not c[3]]
def track(C,p,tol=.4):
    P=pairs(C); d=[abs(np.log(q[0]/p[0]))+abs(np.log(abs(q[1]/p[1])))+abs(np.log(abs(q[2]/p[2]))) for q in P]; i=int(np.argmin(d)) if d else None
    return (P[i],d[i]) if d and d[i]<tol else (None,9)
rng=np.random.default_rng(21); done=0; stat=Counter()
while done<int(sys.argv[1]):
    C=norm1(haar(rng)); cr=crit(C)
    if any(c[1] is None for c in cr) or sum(c[3] for c in cr)!=14: continue
    P=[p for p in pairs(C) if abs(p[0])<1]
    if len(P)!=1: continue
    p=P[0]; C0=C; states={}; ok=True
    for it in range(60):
        s=-np.log(abs(p[0])); 
        if s<0.004 and 'in' not in states: states['in']=C; pin=p
        if s<-0.004: states['out']=C; pout=p; break
        g=[]
        for b in B:
            q1,_=track(C@expH(b,1e-5),p); q2,_=track(C@expH(b,-1e-5),p)
            if q1 is None or q2 is None: ok=False; break
            g.append((-np.log(abs(q1[0]))+np.log(abs(q2[0])))/2e-5)
        if not ok: break
        g=np.array(g); goal=-min(0.02,max(abs(s)*.5,0.004)); dx=g*goal/(g@g)
        if np.linalg.norm(dx)>.05: dx*=.05/np.linalg.norm(dx)
        C1=C@expH(np.tensordot(dx,B,1),1.)
        if sum(c[3] for c in crit(C1))!=14: ok=False; break
        q,_=track(C1,p)
        if q is None: ok=False; break
        C,p=C1,q
    if not ok or len(states)<2: stat['no crossing reached']+=1; continue
    d1=info(states['in'])
    if d1 is None: stat['info']+=1; continue
    d2=info(states['out'],(d1['ph'],d1['th']))
    if d2 is None: stat['info']+=1; continue
    def where(d,p):
        t0=np.angle(p[0])%(2*np.pi)
        for k in range(len(d['th'])):
            for m in (-1,0,1):
                a=d['th'][k]; b=d['th'][k+1] if k<len(d['th'])-1 else d['th'][0]+2*np.pi
                if a<t0+2*np.pi*m<b: return k,(t0+2*np.pi*m-a),(b-t0-2*np.pi*m)
    w1=where(d1,pin); w2=where(d2,pout); k=[w1[0]]
    print('pair: |log|w|| in/out',-np.log(abs(pin[0])),-np.log(abs(pout[0])),'phase in',d1['ph'][w1[0]],'dist to letters',np.round(w1[1:],4),'phase out',d2['ph'][w2[0]],np.round(w2[1:],4))
    typ=d1['ph'][k[0]]; stat['crossing in '+typ]+=1
    nm='abch' if typ=='N' else 'ABCG'; done+=1
    a=[(n,x) for n,x in d1['v'].items() if n[0] in nm]; b=[(n,x) for n,x in d2['v'].items() if n[0] in nm]
    P1=pattern([n for n,_ in a],np.array([x for _,x in a])); P2=pattern([n for n,_ in b],np.array([x for _,x in b]))
    P2b=[(r,M if abs(M-P1[0][1]).sum()<abs(M+P1[0][1]).sum() else -M) for r,M in P2]
    print(d1['L'],typ,'closures %.0e %.0e'%(d1['clo'],d2['clo']),[n for n,_ in a],'before',P1[0][1].astype(int),'%.0e'%P1[0][0],'after',P2b[0][1].astype(int),'%.0e'%P2b[0][0],'| values before/after',np.round([x for _,x in a],3),np.round([x for _,x in b],3)); sys.stdout.flush()
print(stat)
