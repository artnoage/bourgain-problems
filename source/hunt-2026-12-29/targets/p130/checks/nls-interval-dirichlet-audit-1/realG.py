# The true functions for f(y)=y (b=1): P (degree 4 of P_red), F_(1), brackets; expansions at +h and -h (exact rational arithmetic).
# Convention: the factors -i are omitted: F~ = P~/D, bracket without -i.  F~ is the symmetric coefficient (section 3.1).
import sys, random, itertools
from fractions import Fraction as Fr
from collections import Counter
from classG import Br, ks, pair, expansion, br, randlp, bracket
def has_simple(L):
    c=Counter(L); return any(c[(n,1)]==1 and c[(n,-1)]==1 for n,_ in L)
def k0(L):
    k=Counter()
    for n,s in L: k[n]-=s
    return not any(k.values())
class P4:                                     # b/12 for k != 0, -b/12 for |u_n|^4, 0 if there are simple pairs
    degs=(4,)
    def __call__(s,L):
        L=tuple(sorted(L))
        if len(L)!=4: return Fr(0)
        if not k0(L): return Fr(1,12)
        return Fr(0) if has_simple(L) else Fr(-1,12)
class P4n(P4):                                # P_(4)
    def __call__(s,L): return Fr(0) if len(L)!=4 or k0(L) else Fr(1,12)
class F1:
    degs=(4,)
    def __call__(s,L):
        if len(L)!=4 or k0(L): return Fr(0)
        return Fr(1,12)/ks(L)[2]
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); H=10**26
P,Pn,F=P4(),P4n(),F1()
A1=Br(P,F,(6,)); A1n=Br(Pn,F,(6,)); 
class Sum:                                    # terms of degree 6 and 8 of P^0 = P - P_(4) + sum 1/n! ad^n(P - P_(4)/(n+1)), without the powers of -i
    pass
A2=Br(Br(P,F,(6,)),F,(8,)); A2n=Br(Br(Pn,F,(6,)),F,(8,))
st={}
def rec(name,lp,G):
    r=len(lp)+2; q=r*max(br(m) for m,_ in lp); c,p,_=ks(lp); dg=(c==0 and p==0)
    cp=expansion(G,lp,H,1); cm=expansion(G,lp,H,-1)
    d=max(abs(x-y)*Fr(H)**(6-k)/Fr(q)**12 for k,(x,y) in enumerate(zip(cp,cm)))
    s=max(abs(x)/Fr(q)**(2*k) for k,x in enumerate(cp))
    odd=max(abs(x)/Fr(q)**(2*k) for k,x in enumerate(cp) if k%2)
    e=st.setdefault((name,dg,c),[0,0,0,0,0]); e[0]+=1; e[1]=max(e[1],float(d)); e[2]=max(e[2],float(s)); e[3]=max(e[3],float(odd)); e[4]+= (abs(cp[0])>Fr(1,H//10**6))
for t in range(n):
    lp=randlp(rng,4,rng.choice((1,3,20,300))); rec('P',lp,P); rec('F_(1)',lp,F)
    lp=randlp(rng,6,rng.choice((1,2,5,30))); rec('{P,F}',lp,A1); rec('{P_(4),F}',lp,A1n)
    if t%3==0:
        while True:
            lp=randlp(rng,6,rng.choice((1,2,5,30)))
            if ks(lp)[:2]==(0,0): break
        rec('{P,F}',lp,A1); rec('{P_(4),F}',lp,A1n)
    if t%4==0:
        lp=randlp(rng,8,rng.choice((1,2,4))); rec('ad^2 P',lp,A2); rec('ad^2 P_(4)',lp,A2n)
print('function, diagonal, c\': cases, max |c_k(+)-c_k(-)|h^(6-k)/q^12, max|c_k|/q^2k, the same for odd k, cases with c_0<>0')
for k in sorted(st): print('%-12s %-5s %2d : %5d  %9.3g  %9.3g %9.3g  %5d'%(*k,*st[k]))
# the identity of Lemma 3.12 for the diagonal lambda' = {(a,+)^2,(a,-)^2}: coefficient of |u_a|^4|u_h|^2 in (1/2){P_(4),F_(1)} is -1/(2(a-h)^2)
for a in range(-3,4):
    for h in range(-9,10):
        if h==a: continue
        L=[(a,1),(a,1),(a,-1),(a,-1),(h,1),(h,-1)]
        orderings=720//(2*2)
        # {Q,F} = -i * bracket, F = P/(iD) = -i P/D  ->  factor (-i)^2 = -1
        assert -Fr(1,2)*A1n(L)*orderings==-Fr(1,2*(a-h)**2)
print('Lemma 3.12: coefficients of |u_a|^4 |u_h|^2 right for |a|<=3, |h|<=9')
