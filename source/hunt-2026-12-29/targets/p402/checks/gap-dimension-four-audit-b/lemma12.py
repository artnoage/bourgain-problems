"""Lemma 1.2 with l=1 as it is used in Lemma 4.2 (|y-y'|>=w, eps=2w^6) and the dual form of the second derivation.
For random data that satisfy d(R_{x-y}n,R_{x-y'}n')<=eps the best of the five circles (i),(ii) and of the 3-sphere (iii)
must contain x up to C0*eps^{1/2}/|y-y'|.  Degenerate positions (e nearly parallel / orthogonal to n) are sampled on purpose.
Also: dir(B,x)=t^perp in case (iii), and the last step of Lemma 4.2(iii): a line at x within 1/9 of t is transversal to B."""
import numpy as np
rng=np.random.default_rng(402)
d=4
unit=lambda v: v/np.linalg.norm(v)
J=lambda v: v/(v@v)
R=lambda v: np.eye(d)-2*np.outer(v,v)/(v@v)
V=lambda x: np.concatenate([x,[x@x,1.0]])
D=lambda x,h: np.concatenate([h,[2*x@h,0.0]])
def dl(a,b): a,b=unit(a),unit(b); return np.linalg.norm(np.outer(a,a)-np.outer(b,b),2)
def proj(cols): Q,_=np.linalg.qr(np.array(cols).T); return Q@Q.T
def dist(om,P): return np.linalg.norm(om-P@om)
def perp(n): # orthonormal basis of n^perp
    Q,_=np.linalg.qr(np.column_stack([n,rng.normal(size=(d,d-1))])); return Q[:,1:]
def gset(N,N2):
    """the lines v1+-v2 (for l=1 u1+-u2 give the same two lines)"""
    a,b=unit(N),unit(N2); return [a+b,a-b]
worst={}
cnt={'i':0,'ii':0,'iii':0}
def rec(k,v): worst[k]=max(worst.get(k,-np.inf),v)
trials=0
for it in range(120000):
    y=rng.uniform(-1,1,d); s=10**rng.uniform(-2,0)
    yp=y+s*unit(rng.normal(size=d))
    n=unit(rng.normal(size=d)); eps=10**rng.uniform(-11,-4)
    if eps>s*1e-1: continue
    # choose e with |P_n e| or |P_{n^perp} e| on all scales
    mode=rng.integers(3); th=10**rng.uniform(-7,0)
    m=unit(rng.normal(size=d)); m=unit(m-(m@n)*n)
    e = unit(rng.normal(size=d)) if mode==0 else (np.cos(th)*n+np.sin(th)*m if mode==1 else np.sin(th)*n+np.cos(th)*m)
    z2=J(yp-y); z=z2+e*rng.uniform(-3,3)*np.linalg.norm(z2)
    if not (0.4<np.linalg.norm(z)<5): 
        # choose the length so that |z| is of order one, if possible
        b=z2@e; c=z2@z2-1.0; disc=b*b-c
        if disc<0: continue
        z=z2+(-b+rng.choice([-1,1])*np.sqrt(disc))*e
    x=y+J(z)
    if np.linalg.norm(x-yp)<0.1 or np.linalg.norm(x)>4 or np.linalg.norm(x-y)<0.1: continue
    np_=unit(R(x-yp)@(R(x-y)@n)+0.5*eps*unit(rng.normal(size=d)))   # n'
    if dl(R(x-y)@n,R(x-yp)@np_)>eps: continue
    trials+=1
    N2=R(yp-y)@np_
    vals={}
    ci=[]
    for G0 in gset(n,N2):
        if np.linalg.norm(G0)<1e-14: continue
        P=proj([V(y),D(y,unit(G0)),V(yp)]); ci.append(dist(V(x),P))
    vals['i']=min(ci)
    vals['ii']=dist(V(x),proj([V(y),D(y,n),V(yp)]))
    pn=perp(n); PB=proj([V(y)]+[D(y,pn[:,j]) for j in range(3)]+[V(yp)])
    vals['iii']=dist(V(x),PB)
    k=min(vals,key=vals.get); cnt[k]+=1
    e1=np.sqrt(eps)/s
    rec('min dist/(eps^.5/|y-y\'|)',vals[k]/e1)
    if vals['iii']<=5*e1 and e1<1e-3 and np.linalg.norm(x-y)>0.3:
        S=proj([V(y)]+[D(y,pn[:,j]) for j in range(3)]+[V(x)])
        b='eps1~1e%d: '%int(np.floor(np.log10(e1))); rec(b+'(iii) d(B,S(y,x;n^perp))/(5 eps1)',np.linalg.norm(PB-S,2)/(5*e1))
        t=unit(R(x-y)@n)
        # direction of B at x : {h: D_x h in B}  -> its normal is t
        rec(b+'(iii) max_{h in t^perp} dist(D_x h,B)/(5 eps1)',max(dist(D(x,h),PB) for h in perp(t).T)/(5*e1))
        g=unit(t+np.tan(np.arcsin(1/9))*unit(perp(t)@rng.normal(size=3)))
        rec(b+'-(iii) dist(D_x g,B) for g within 1/9 of t (min)',-dist(D(x,g),PB))
print('trials',trials,'classified',cnt)
for k,v in sorted(worst.items()): print('%-55s %.4g'%(k,v))
