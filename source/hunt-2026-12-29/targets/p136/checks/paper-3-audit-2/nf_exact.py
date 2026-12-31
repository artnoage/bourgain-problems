# Exact check of Lemma 3.4, 3.5, 5.1: resonant parts of the normal form of the truncated system, by direct expansion.
# Polynomials: coefficient of a monomial (multisets n, m).  chi = i*chih with chih real, {P, i chih} = sum_p (P_{z_p} chih_{zb_p} - P_{zb_p} chih_{z_p}).
import sys, itertools, random
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial
from collections import Counter

class Sys:
    def __init__(s, d, G, inB, lam=Fr(1)):
        s.d=d; s.G=G; s.inB=inB; s.lam=lam
        s.H4=lru_cache(None)(s._H4); s.chi=lru_cache(None)(s._chi); s.h0=lru_cache(None)(s._h0)
        s.b1H=lru_cache(None)(lambda n,m:s.bracket(s.H4,n,m)); s.b1h=lru_cache(None)(lambda n,m:s.bracket(s.h0,n,m))
    def om(s,n): return sum(s.G[i][j]*n[i]*n[j] for i in range(s.d) for j in range(s.d))
    def Om(s,n,m): return sum(map(s.om,n))-sum(map(s.om,m))
    def perms(s,t):
        r=factorial(len(t))
        for c in Counter(t).values(): r//=factorial(c)
        return r
    def ok(s,n,m):
        return all(s.inB(x) for x in n+m) and all(sum(x[i] for x in n)==sum(x[i] for x in m) for i in range(s.d))
    def _H4(s,n,m):
        if not s.ok(n,m): return Fr(0)
        return s.lam/2*s.perms(n)*s.perms(m)
    def _h0(s,n,m): return s.H4(n,m) if n==m else Fr(0)
    def _chi(s,n,m):
        if not s.ok(n,m) or n==m: return Fr(0)
        return s.H4(n,m)/s.Om(n,m)
    def bracket(s,P,n,m):
        # coefficient of the monomial (n,m) in {P, i chih}; chih quartic
        tot=Fr(0); cn=Counter(n); cm=Counter(m)
        def subs(t,k): return set(itertools.combinations(t,k))
        def rem(t,u):
            c=Counter(t); c.subtract(Counter(u)); return tuple(sorted(c.elements()))
        # term 1: chih_{zb_p}: C = z_a z_b zb_c , p=a+b-c ; P_{z_p}: A = rest
        for ab in subs(n,2):
            for c in subs(m,1):
                p=tuple(ab[0][i]+ab[1][i]-c[0][i] for i in range(s.d))
                if not s.inB(p): continue
                x=s.chi(tuple(sorted(ab)),tuple(sorted(c+(p,))))
                if x==0: continue
                x*=(1 if c[0]!=p else 2)
                An=rem(n,ab); Am=rem(m,c)
                y=P(tuple(sorted(An+(p,))),Am)*(An.count(p)+1)
                tot+=x*y
        for ab in subs(m,2):
            for c in subs(n,1):
                p=tuple(ab[0][i]+ab[1][i]-c[0][i] for i in range(s.d))
                if not s.inB(p): continue
                x=s.chi(tuple(sorted(c+(p,))),tuple(sorted(ab)))
                if x==0: continue
                x*=(1 if c[0]!=p else 2)
                An=rem(n,c); Am=rem(m,ab)
                y=P(An,tuple(sorted(Am+(p,))))*(Am.count(p)+1)
                tot-=x*y
        return tot
    def sextic(s,n,m): return s.b1H(n,m)/2
    def octic(s,n,m):  # 1/3 {{H4,chi},chi} + 1/6 {{h0,chi},chi}
        return s.bracket(s.b1H,n,m)/3+s.bracket(s.b1h,n,m)/6
    def formula35(s,n,m):
        # -lam^2/18 sum 1/D_jl over (j,l) with contraction index in B ; symmetric coefficient -> monomial coefficient
        def ip(p,q): return sum(s.G[i][j]*p[i]*q[j] for i in range(s.d) for j in range(s.d))
        t=Fr(0); full=True
        for j in range(3):
            j1,j2=[a for a in range(3) if a!=j]
            for l in range(3):
                p=tuple(n[j1][i]+n[j2][i]-m[l][i] for i in range(s.d))
                if not s.inB(p): full=False; continue
                D=ip(tuple(n[j1][i]-m[l][i] for i in range(s.d)),tuple(n[j2][i]-m[l][i] for i in range(s.d)))
                t+=1/D
        return -s.lam**2/18*t*s.perms(n)*s.perms(m), full

def resonances(S,pts,j):
    idx={}
    for n in itertools.combinations_with_replacement(sorted(pts),j):
        key=(tuple(sum(x[i] for x in n) for i in range(S.d)), sum(map(S.om,n)))
        idx.setdefault(key,[]).append(n)
    for k,v in idx.items():
        for a in v:
            for b in v:
                if a!=b: yield a,b

if __name__=="__main__":
    random.seed(1)
    # d=1, B={-N..N}
    for N in (4,6,9):
        S=Sys(1,[[Fr(1)]],lambda x,N=N:abs(x[0])<=N)
        tot=nz=0; bad=0; viol=0; tri=0
        for n,m in resonances(S,[(k,) for k in range(-N,N+1)],3):
            tot+=1
            assert not (set(n)&set(m)), "common index in nontrivial sextic resonance"
            c=S.sextic(n,m); f,full=S.formula35(n,m)
            if c!=f: bad+=1
            if full and c!=0: viol+=1
            if max(abs(x[0]) for x in n+m)<=N/3 and c!=0: viol+=1
            if c!=0: nz+=1
        print("d=1 N=%d: nontrivial sextic resonances %d, nonzero coefficient %d, formula (3.8) wrong: %d, violations of vanishing: %d"%(N,tot,nz,bad,viol))
    # d=2, generic rational G : resonance <=> S=0 in the box
    for trial in range(2):
        G=[[Fr(1),Fr(random.randint(10**6,3*10**6),10**7+19)],[None,Fr(random.randint(8*10**6,2*10**7),10**7+79)]]; G[1][0]=G[0][1]
        N2=8  # B={|n|^2<=8}
        S=Sys(2,G,lambda x:x[0]**2+x[1]**2<=N2)
        pts=[(a,b) for a in range(-3,4) for b in range(-3,4) if a*a+b*b<=N2]
        tot=nz=bad=viol=0; mind=9
        for n,m in resonances(S,pts,3):
            Sm=[[sum(x[i]*x[j] for x in n)-sum(x[i]*x[j] for x in m) for i in range(2)] for j in range(2)]
            assert Sm==[[0,0],[0,0]]
            tot+=1; assert not (set(n)&set(m))
            c=S.sextic(n,m); f,full=S.formula35(n,m)
            if c!=f: bad+=1
            if full and c!=0: viol+=1
            if c!=0:
                nz+=1; L=sorted([x[0]**2+x[1]**2 for x in n+m],reverse=True)
                if L[0]*9<=N2: viol+=1
        print("d=2 |n|^2<=%d: nontrivial sextic resonances %d, nonzero %d, formula wrong %d, violations %d"%(N2,tot,nz,bad,viol))
