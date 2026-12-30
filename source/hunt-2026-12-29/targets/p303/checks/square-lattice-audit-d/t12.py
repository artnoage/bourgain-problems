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
while done<1:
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
    done+=1; Ci,Co=states['in'],states['out']
    U=Ci.conj().T@Co; w_,X=np.linalg.eig(U); H=X@np.diag(np.angle(w_))@np.linalg.inv(X); H=(H+H.conj().T)/2
    print('norm of the step',np.linalg.norm(H))
    prev=pin; tab=[]
    for t in np.linspace(0,1,41):
        Ct=Ci@expH(H,t); q,_=track(Ct,prev)
        if q is None: print('lost',t); break
        prev=q; re=[(np.angle(complex(c[0])),complex(c[1]),complex(c[2])) for c in crit(Ct) if c[3]]
        a=np.angle(q[0]); ds=sorted([((a-x[0]+np.pi)%(2*np.pi)-np.pi,abs(np.log(abs(q[1]))),abs(np.log(abs(q[2])))) for x in re],key=lambda x:abs(x[0]))[:2]
        tab.append((t,-np.log(abs(q[0])),ds[0][0],ds[1][0],ds[0][1],ds[0][2],len(re)))
        print('t %.3f  -log|w| %+.6f  angle - nearest real level %+.6f  (next %+.4f)  |log|x|| %.4f |log|y|| %.4f  r %d'%tab[-1])
    lo=[a for a,b in zip(tab,tab[1:]) if a[1]*b[1]<0]
    for a in lo:
        l,h=a[0],a[0]+1/40; p0=None
        q,_=track(Ci@expH(H,l),pin,2.); p=q; sl=np.sign(-np.log(abs(p[0])))
        for _ in range(40):
            m=(l+h)/2; q,_=track(Ci@expH(H,m),p,2.)
            if np.sign(-np.log(abs(q[0])))==sl: l=m; p=q
            else: h=m
        Ct=Ci@expH(H,(l+h)/2); q,_=track(Ct,p,2.); d=info(Ct); 
        a_=np.angle(q[0])%(2*np.pi); 
        print('crossing at t = %.6f, -log|w| = %.1e'%((l+h)/2,-np.log(abs(q[0]))),'phases', None if d is None else where(d,q), None if d is None else d['ph'][where(d,q)[0]], None if d is None else d['L'])
