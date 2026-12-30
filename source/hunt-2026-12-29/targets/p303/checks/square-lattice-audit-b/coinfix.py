"""duplicate-safe version: falls back to mpmath (50 digits) for the roots of Disc"""
import numpy as np, mpmath as mp
import coinlib as cl
from coinlib import *

def dup(cp, tol=1e-9):
    for i in range(len(cp)):
        for j in range(i):
            if abs(cp[i][2]-cp[j][2]) < tol and abs(cp[i][0]-cp[j][0]) < tol and abs(cp[i][1]-cp[j][1]) < tol:
                return True
    return False

def mpconv(a, b):
    r = [mp.mpc(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j] += x*y
    return r
def mpadd(L):
    n=max(len(l) for l in L); r=[mp.mpc(0)]*n
    for l in L:
        for i,x in enumerate(l): r[i]+=x
    return r
def mps(c,a): return [c*x for x in a]

def crit_mp(q):
    mp.mp.dps = 50
    Q=[[[mp.mpc(q[a,b,l]) for l in range(3)] for b in range(3)] for a in range(3)]
    # quartic coefficients as polynomials in w
    D=[[mp.mpc(0)] for _ in range(5)]
    for a in range(3):
        for a2 in range(3):
            t1=mpconv(Q[a][1],Q[a2][1]); t2=mps(-4,mpconv(Q[a][2],Q[a2][0]))
            D[a+a2]=mpadd([D[a+a2],t1,t2])
    e,d,c,b,a=D
    I=mpadd([mps(12,mpconv(a,e)),mps(-3,mpconv(b,d)),mpconv(c,c)])
    J=mpadd([mps(72,mpconv(mpconv(a,c),e)),mps(9,mpconv(mpconv(b,c),d)),mps(-27,mpconv(a,mpconv(d,d))),mps(-27,mpconv(e,mpconv(b,b))),mps(-2,mpconv(c,mpconv(c,c)))])
    P=mpadd([mps(4,mpconv(I,mpconv(I,I))),mps(-1,mpconv(J,J))])
    P=P[4:21]
    r=mp.polyroots(P[::-1],maxsteps=400,extraprec=400)
    out=[]
    for w in r:
        co=[mp.polyval(x[::-1],w) for x in D]
        # double root of the quartic : gcd via derivative roots
        dco=[i*co[i] for i in range(1,5)]
        rr=mp.polyroots(dco[::-1],maxsteps=200,extraprec=200)
        X=min(rr,key=lambda t:abs(mp.polyval(co[::-1],t))/(1+abs(t))**4)
        abc=[sum(Q[a_][b_][l]*X**a_*w**l for a_ in range(3) for l in range(3)) for b_ in range(3)]
        Y=-abc[1]/(2*abc[2])
        X,Y,w2,err=newton(q,complex(X),complex(Y),complex(w))
        out.append((X,Y,w2,err))
    return out

class Coin2(cl.Coin):
    def __init__(self, C):
        super().__init__(C)
        self.mp=False
        if dup(self.cp) or max(e for *_,e in self.cp)>1e-9:
            self.cp = crit_mp(self.q); self.mp=True
        self.dup = dup(self.cp)

def check(K):
    L=K.word(); n=len(L); ty=[x[1] for x in L]
    ok = ty.count('N')==2 and ty.count('G')==2 and all((ty[i-1],L[i][0],ty[i]) in ALLOWED for i in range(n))
    # indices i,j,i',j' : word (6.3)
    if not ok: return False,None,L
    idx=[i for i in range(n) if ty[i]=='N']
    forms=[]
    for i in idx:
        w=''.join(L[(i+1+j)%n][0] for j in range(n)); forms.append(w)
    return True,(n,min(forms)),L

if __name__=='__main__':
    import sys, re, time
    from collections import Counter
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
    cnt=Counter(); bad=0; nmp=0; skipped=0
    rx=re.compile(r'^s((se)*)ee((es)*)ss((se)*)ee((es)*)s$')
    for t in range(N):
        K=Coin2(haar(rng)); nmp+=K.mp
        if K.dup: skipped+=1; continue
        ok,f,L=check(K)
        if not ok or not rx.match(f[1]):
            bad+=1; print('BAD',t,[(l,tt,b-a) for l,tt,(a,b) in L]); continue
        cnt[f]+=1
    for k,v in sorted(cnt.items()): print(v,k)
    print('total',N,'bad',bad,'mp',nmp,'skipped',skipped)
