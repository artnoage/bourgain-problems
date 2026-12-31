# One symbolic sweep of Section 3.6 (Step 1) for f(y)=y, exactly, in the degrees 6, 8, 10, with the true sets S_i (Gamma=2^10).
# ad_F G = -B(G, P/D), where B is the bracket (3.1) without -i, F = P/(iD). All functions are real symmetric coefficients.
import sys, random, itertools
from fractions import Fraction as Fr
from classG import ks, pair, solve, br, randlp
from realG_f import P40, Pn, F1, k0
GAMMA=2**10
def split(L):
    M=sorted(L,key=lambda x:(-br(x[0]),x[0],x[1])); return M[:2],tuple(sorted(M[2:]))
def idx(L):                                    # number i with L in S_i, or None if L is not in P
    a,lp=split(L); q=len(L)*max(br(n) for n,_ in lp); c,p,_=ks(lp)
    if min(abs(a[0][0]),abs(a[1][0]))<GAMMA*q*q or (c==0 and p==0): return None
    return q.bit_length()-1
def B(A,F,L,r1,r2):                           # part (r1,r2) of the bracket; A, F functions of sorted tuples; or a joint function
    r=len(L); s=Fr(0); cnt=0
    for J in itertools.combinations(range(r),r1-1):
        X=[L[i] for i in J]; c=sum(t for n,t in X); cnt+=1
        if abs(c)!=1: continue
        n0=c*sum(t*n for n,t in X); Y=[L[i] for i in range(r) if i not in J]
        va=tuple(sorted(X+[(n0,-c)])); vb=tuple(sorted([(n0,c)]+Y))
        if F is None: s+=-c*A(va,vb)
        else:
            f=F(vb)
            if f: s+=-c*A(va)*f
    return r1*r2*s/cnt
memo={}
def mem(name):
    def deco(f):
        d=memo.setdefault(name,{})
        def g(L):
            L=tuple(sorted(L))
            if L not in d: d[L]=f(L)
            return d[L]
        return g
    return deco
# Step 0
@mem('P06')
def P06(L): return -B(lambda x:P40(x)+Pn(x)/2,F1,L,4,4)
def ad1(w):
    @mem('ad1'+str(w))
    def f(L): return -B(lambda x:P40(x)+w*Pn(x),F1,L,4,4)
    return f
a23=ad1(Fr(2,3)); a34=ad1(Fr(3,4))
@mem('P08')
def P08(L): return -B(a23,F1,L,6,4)/2
@mem('ad2')
def ad2(L): return -B(a34,F1,L,6,4)
@mem('P010')
def P010(L): return -B(ad2,F1,L,8,4)/6
# the sweep
def D8(L,cond):                               # sum of Delta_{m,8} over the m with cond(m)
    def F(x):
        i=idx(x)
        return Fr(0) if i is None or not cond(i) else P06(x)/ks(x)[2]
    return -B(P40,F,L,4,6)
@mem('F8')
def F8(L):                                     # coefficient of hat F_l in degree 8, l=idx(L)
    i=idx(L)
    return Fr(0) if i is None else (P08(L)+D8(L,lambda m:m<i))/ks(L)[2]
def D10(L,cond):                              # sum of Delta_{l,10} over the l with cond(l)
    def F(x):
        i=idx(x); return Fr(0) if i is None or not cond(i) else F8(x)
    def J(a,b):
        l=idx(b)
        if l is None or not cond(l): return Fr(0)
        i=idx(a)
        if i is not None and i<l: return Fr(0)
        w=Fr(1,2) if i==l else 1
        return w*P06(a)*P06(b)/ks(b)[2]
    return -B(P40,F,L,4,8)-B(J,None,L,6,6)
def Pinf(L):
    L=tuple(sorted(L)); i=idx(L); r=len(L); c=(lambda l:True) if i is None else (lambda l:l>=i)
    if r==6: return P06(L) if i is None else Fr(0)
    if r==8: return (P08(L) if i is None else 0)+D8(L,c)
    return (P010(L) if i is None else 0)+D10(L,c)
def expn(G,lp,H,sg):
    hs=[sg*H*(j+1) for j in range(6)]
    return solve([[Fr(1,h)**k for k in range(6)] for h in hs],[G(list(lp)+pair(lp,h)) for h in hs])
def order(c,H,q): return next((k for k in range(6) if abs(c[k])*Fr(H)**(6-k)>Fr(10)**12*Fr(q)**12),6)
if __name__=='__main__':
    rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); mode=sys.argv[3]; H=10**50; res={}
    for t in range(n):
        r=rng.choice((8,10)); v=rng.choice((1,2,3,6))
        if mode=='nd':
            while True:
                lp=randlp(rng,r,v)
                if ks(lp)[:2]!=(0,0): break
        elif mode=='wide':                     # lambda' contains itself a pair of high letters: there are vertices off the path in S_l, l<s
            while True:
                lp=randlp(rng,r-2,v); q0=(r-2)*max(br(x) for x,_ in lp)
                g=int(GAMMA*q0*q0*rng.choice((1.5,3,9)))*rng.choice((1,-1)); lp=tuple(sorted(list(lp)+pair(lp,g)))
                lp=tuple(sorted([(x+rng.randint(-1,1),s) if abs(x)>1000 else (x,s) for x,s in lp]))
                if ks(lp)[0] in (0,2,-2) and ks(lp)[:2]!=(0,0): break
        else:
            while True:
                lp=randlp(rng,r,v)
                if ks(lp)[:2]==(0,0): break
        q=r*max(br(x) for x,_ in lp); memo_clear=[memo[k].clear() for k in memo]
        cp,cm=expn(Pinf,lp,H,1),expn(Pinf,lp,H,-1)
        G0=P08 if r==8 else (P010 if mode!='wide' else None)
        o0=order(expn(G0,lp,H,1),H,q) if G0 else -1
        d=max(abs(x-y)*Fr(H)**(6-k)/Fr(q)**12 for k,(x,y) in enumerate(zip(cp,cm)))
        print(mode,'r=%d q=%d'%(r,q),'order before',o0,'after',order(cp,H,q),order(cm,H,q),'max|c+-c-|H^(6-k)/q^12=%.2g'%float(d),
              'c_k/q^2k:',' '.join('%.2g'%float(x/Fr(q)**(2*k)) for k,x in enumerate(cp)),lp,flush=True)
