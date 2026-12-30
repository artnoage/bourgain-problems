# Prop. 9.1: expansion of the moments at omega=0
import numpy as np, itertools
from mpmath import mp, mpf
def paths(j):
    # closed paths with j steps in {-1,0,1}; list positions of zero steps
    from collections import Counter
    cnt=Counter()
    def rec(k,pos,s):
        if k==j:
            if pos==0: cnt[tuple(sorted(s))]+=1
            return
        if abs(pos)>j-k: return
        rec(k+1,pos+1,s); rec(k+1,pos-1,s); rec(k+1,pos,s+(pos,))
    rec(0,0,())
    return cnt
G=256; x=np.arange(G)/G
rng=np.random.default_rng(3)
def trig(c,s,z): return sum(ck*np.cos(2*np.pi*(k+1)*z)+sk*np.sin(2*np.pi*(k+1)*z) for k,(ck,sk) in enumerate(zip(c,s)))
def dtrig(c,s,z): return sum(2*np.pi*(k+1)*(-ck*np.sin(2*np.pi*(k+1)*z)+sk*np.cos(2*np.pi*(k+1)*z)) for k,(ck,sk) in enumerate(zip(c,s)))
for trial in range(2):
    c=rng.normal(size=3)*0.4; s=rng.normal(size=3)*0.4
    for j in range(2,9):
        P=paths(j)
        N={};K={}
        for S,m in P.items():
            q=len(S); N[q]=N.get(q,0)+m
            K[q]=K.get(q,0)+m*0.5*sum((a-b)**2 for a in S for b in S)
        def M(w):
            tot=0
            for S,m in P.items():
                p=np.ones(G)
                for a in S: p=p*trig(c,s,x+a*w)
                tot+=m*p.mean()
            return tot
        h=2e-3
        # 6th order second derivative
        d2=(2*M(3*h)-27*M(2*h)+270*M(h)-490*M(0)+270*M(-h)-27*M(-2*h)+2*M(-3*h))/(180*h*h)
        u=trig(c,s,x); du=dtrig(c,s,x)
        pred0=sum(N[q]*np.mean(u**q) for q in N)
        pred2=-sum(K[q]*np.mean(du**2*u**(q-2)) for q in K if q>=2)
        print(trial,j,'N',dict(sorted(N.items())),'K',dict(sorted((q,k) for q,k in K.items() if k)),' M(0) err %.1e'%(M(0)-pred0),' M\'\'(0) %.6f pred %.6f'%(d2,pred2))
