# Lemma 3.2: exact test of the algebra (class F(d,q), filtration (3.10), normal form (3.11), compensation (3.13), order of the remainder)
# Functions are dictionaries  (ns, ms, D, W) -> coefficient ; D = tuple of k (denominators 1/(k.J)), W = tuple of k (ratios (k.J*)/(k.J)).
from fractions import Fraction as Fr
from collections import defaultdict
import random, itertools, sys
random.seed(5)
LAM=Fr(3,2)
modes=[0,1,2,3,4,5,6,7]; idx={n:i for i,n in enumerate(modes)}
def kvec(ns,ms):
    k=[0]*len(modes)
    for m in ms: k[idx[m]]+=1
    for n in ns: k[idx[n]]-=1
    return tuple(k)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def cm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def addto(F,key,c):
    if c==(0,0): return
    a=F.get(key)
    s=c if a is None else (a[0]+c[0],a[1]+c[1])
    if s==(0,0): F.pop(key,None)
    else: F[key]=s
def lin(*prs):
    out={}
    for s,F in prs:
        s=s if isinstance(s,tuple) else (Fr(s),Fr(0))
        for k,c in F.items(): addto(out,k,cm(s,c))
    return out
def rem(t,x):
    t=list(t); t.remove(x); return tuple(t)
def bracket(F,G):
    out={}
    for (n,m,D,W),a in F.items():
        kF=D+W
        for (n2,m2,D2,W2),b in G.items():
            ab=cm(a,b); mi=cm((Fr(0),Fr(-1)),ab)
            DD=tuple(sorted(D+D2)); WW=tuple(sorted(W+W2))
            # monomial-monomial : -i( d_v F d_vbar G - d_vbar F d_v G )
            for l in set(n)&set(m2):
                c=n.count(l)*m2.count(l)
                addto(out,(tuple(sorted(rem(n,l)+n2)),tuple(sorted(m+rem(m2,l))),DD,WW),(mi[0]*c,mi[1]*c))
            for l in set(m)&set(n2):
                c=-m.count(l)*n2.count(l)
                addto(out,(tuple(sorted(n+rem(n2,l))),tuple(sorted(rem(m,l)+m2)),DD,WW),(mi[0]*c,mi[1]*c))
            # derivative on a factor of F (function of J), other on monomial of G, and vice versa
            NN=tuple(sorted(n+n2)); MM=tuple(sorted(m+m2))
            kG=kvec(n2,m2); kFm=kvec(n,m)
            # {phi(J),mono_G} = -i sum_l phi_l ( vbar_l d_vbar - v_l d_v ) mono = -i sum_l phi_l kG_l mono ; phi=1/(k.J): phi_l=-k_l/(k.J)^2
            for k in kF:
                c=-dot(k,kG)
                if c: addto(out,(NN,MM,tuple(sorted(DD+(k,))),WW),(mi[0]*c,mi[1]*c))
            for k in D2+W2:
                c=+dot(k,kFm)
                if c: addto(out,(NN,MM,tuple(sorted(DD+(k,))),WW),(mi[0]*c,mi[1]*c))
    return out
def ev(F,v,vb,Js):
    J=[a*b for a,b in zip(v,vb)]; tot=(Fr(0),Fr(0))
    cache={}
    for (n,m,D,W),c in F.items():
        x=Fr(1)
        for a in n: x*=v[idx[a]]
        for a in m: x*=vb[idx[a]]
        for k in D: x/=dot(k,J)
        for k in W: x*=Fr(dot(k,Js))/dot(k,J)
        tot=(tot[0]+c[0]*x,tot[1]+c[1]*x)
    return tot
# resonant monomials (n,m) with modes 0..7
def resonant(d):
    by=defaultdict(list)
    for n in itertools.combinations_with_replacement(modes,d): by[(sum(n),sum(a*a for a in n))].append(n)
    return [(n,m) for L in by.values() for n in L for m in L if n!=m]
N=int(sys.argv[1]) if len(sys.argv)>1 else 2
nm=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [3,2,1,1]
h={}
for j in range(1,N+2):
    res=resonant(j+2); H={}
    for n,m in random.sample(res,nm[j-1]):
        c=(Fr(random.randint(-5,5),3),Fr(random.randint(-5,5),7))
        addto(H,(n,m,(),()),c); addto(H,(m,n,(),()),(c[0],-c[1]))
    h[j]=H
allk=sorted({kvec(n,m) for H in h.values() for (n,m,_,_) in H})
# J*: orthogonal to one of the harmonics of h_1 (a resonance that must stay), generic otherwise
k0=kvec(*next(iter(h[1]))[:2])
Js=[Fr(random.randint(1,50),7) for _ in modes]
c=Fr(dot(k0,Js),dot(k0,k0)); Js=[a-c*b for a,b in zip(Js,k0)]
assert dot(k0,Js)==0
h0=lambda F:{key:cm((Fr(0),Fr(-1)*LAM),c) for key,c in F.items()}    # {F,h0} = -i lam (k.J) F : factor k.J handled symbolically below
# we never need {F,h0} except for F=chi_j, where it is G-h* (exact), so h0 enters through chi only
def series_ad(S,chi,j,sign,top,h0term):
    # apply exp(sign eta^j ad_chi) to the series S (dict order->function) ; h0term = {h0,chi} exact (or None if series has no h0)
    out={i:dict(F) for i,F in S.items()}
    fact=1; cur={i:F for i,F in S.items()}; r=0; ch0=None
    while True:
        r+=1; fact*=r; new={}
        for i,F in cur.items():
            if i+j<=top and F: new[i+j]=lin((1,new.get(i+j,{})),(1,bracket(F,chi)))
        if h0term is not None and r==1 and j<=top: new[j]=lin((1,new.get(j,{})),(1,h0term))
        new={i:F for i,F in new.items() if F}
        if not new: break
        for i,F in new.items(): out[i]=lin((1,out.get(i,{})),(Fr(sign**r,fact),F))
        cur=new
    return out
def stats(F): return (max([len(k[0]) for k in F],default=0),max([len(k[2]) for k in F],default=0),max([len(k[3]) for k in F],default=0),len(F))
S={j:h[j] for j in h}; chis={}; ichi={}
for j in range(1,N+1):
    G=S[j]; assert stats(G)[0]<=3*j and stats(G)[1]<=2*(j-1),("G_j not in F_j",j,stats(G))
    star={};chi={};IC={}
    for (n,m,D,W),c in G.items():
        k=kvec(n,m)
        if dot(k,Js)==0: addto(star,(n,m,D,W),c)
        else:
            addto(chi,(n,m,tuple(sorted(D+(k,))),W),cm((Fr(0),1/LAM),c))
            addto(IC,(n,m,D,tuple(sorted(W+(k,)))),(c[0]/LAM,c[1]/LAM))   # (3.13)
    assert stats(chi)[1]<=2*j-1
    S=series_ad(S,chi,j,+1,N,lin((1,star),(-1,G)))
    assert not lin((1,S[j]),(-1,star)); chis[j]=chi; ichi[j]=IC
    print("j=%d  G_j (d,q,#ratios,#terms)=%s chi_j=%s  resonant part kept: %d terms"%(j,stats(G),stats(chi),len(star)))
# T^{-1} I = e^{-eta ad chi_1} ... e^{-eta^N ad chi_N} I  ; {I,chi_j}=ichi_j
T={}
for j in range(N,0,-1):
    T=series_ad(T,chis[j],j,-1,N,ichi[j])
for j in range(1,N+1):
    print("I_%d (d,q,#ratios,#terms)=%s, allowed d<=%d q<=%d"%(j,stats(T[j]),3*j,2*(j-1)))
    assert stats(T[j])[0]<=3*j and stats(T[j])[1]<=2*(j-1)
# coefficients of eta^i in {I~,h}
def brI(F): return {key:cm((Fr(0),Fr(-1)*dot(kvec(key[0],key[1]),Js)),c) for key,c in F.items()}     # {I,F}=-i(k.J*)F
v=[Fr(random.randint(1,60),13) for _ in modes]; vb=[Fr(random.randint(1,60),11) for _ in modes]; J=[a*b for a,b in zip(v,vb)]
for i in range(1,2*N+2):
    tot=(Fr(0),Fr(0)); q=0; mx=0
    if i<=N+1:
        e=ev(brI(h[i]),v,vb,Js); tot=(tot[0]+e[0],tot[1]+e[1]); mx=max(mx,abs(float(e[0])))
    for j in range(1,N+1):
        if j==i:   # {I_j,h0} = -i lam (k.J) I_j
            for key,c in T[j].items():
                e=ev({key:c},v,vb,Js); f=cm((Fr(0),-LAM*dot(kvec(key[0],key[1]),J)),e); tot=(tot[0]+f[0],tot[1]+f[1]); mx=max(mx,abs(float(f[0])))
        if 1<=i-j<=N+1:
            B=bracket(T[j],h[i-j]); q=max(q,stats(B)[1]); e=ev(B,v,vb,Js); tot=(tot[0]+e[0],tot[1]+e[1]); mx=max(mx,abs(float(e[0])))
    print("coefficient of eta^%d in {I~,h}: %s   (max number of denominators %d; allowed for i>N: %d; size of single terms %.2e)"%(i,"0 exactly" if tot==(0,0) else "nonzero, %.3e"%float(abs(tot[0])+abs(tot[1])),q,2*N-1,mx))
    if i<=N: assert tot==(0,0)
    else: assert q<=2*N-1
