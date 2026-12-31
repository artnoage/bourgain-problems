# Follow families of exactly resonant indices (sum k = sum nk = sum n^2k = 0) through all generations of the scheme of the audited version (v1).
# All sizes are log2; exponents are given in units of m_n.  Pure bookkeeping of the definitions in Sections 5, 6 (no estimate is taken from the lemmas).
from math import ceil, log2
M=10**15; q=10**8; mu=1e-3; g=1e-4
def gens(m0,nmax=40000):
    m=[m0]
    while len(m)<nmax: m.append(-(-m[-1]*1001//1000))
    return m
def follow(name,letters,m0,m,verbose=True):
    """letters: list of (log2 size nu, multiplicity)"""
    LA=0.99*m0+2.5                                   # A = 2^-LA
    a=lambda nu: LA+M*nu                              # a_N = 2^-a(nu)
    numax=max(nu for nu,_ in letters)
    st=None; rows=[]; entry=None; lastweak=None; firstact=None; weakmin=9e99; resfail=None
    for n,x in enumerate(m):
        if numax>3*x/q: continue                      # not all modes dynamic: the term is one of the V^(l), l>n
        if entry is None: entry=n
        def unit(nu):
            close = a(nu)<=(1.2+g)*x+q*nu
            return (((1.2+2*g)*x+q*nu) if close else min(1.2*x+q*nu,2.4*x)), close
        amp=0; umax=0; stat=''
        for nu,mult in letters:
            u,c=unit(nu); amp+=mult*(a(nu) if c else u)/2; umax=max(umax,u); stat+='c' if c else 'f'
        rel=(amp-umax)/x                              # size of the term relative to the action unit of its smallest mode: 2^{-rel x}
        act=any(a(nu)<=0.99*x for nu,_ in letters)
        if n==entry: first=(n,x,rel,stat,act)
        if not act:
            if rel<weakmin: weakmin=rel; wk=(n,rel,stat)
            lastweak=(n,rel,stat)
        else:
            if firstact is None: firstact=(n,rel,stat,x)
            if rel<1.725:                             # would violate "good" if it were still there
                resfail=(n,rel,x); break
    if verbose:
        l=first
        print(f"\n{name}\n  dynamic from generation {l[0]} on (m_l={l[1]:.4g}, status {l[3]}, {'strong' if l[4] else 'weak'}); size 2^-({l[2]:.4f} m_l) relative to the smallest unit"
              + (f"; relative to u^-: {l[2]:.4f} (Lemma 5.5(c) needs 2.39)" if l[0]>0 else ""))
        if lastweak: print(f"  weak until generation {lastweak[0]}; smallest exponent while weak {wk[1]:.5f} at generation {wk[0]} ({wk[2]}) (needed: 1.752)")
        x1=firstact[3]; F=firstact[1]-(1-mu/8)*(1+mu)
        print(f"  strong from generation {firstact[0]}: exponent {firstact[1]:.5f} (needed for a good box: 1.725); generating function 2^-({F:.4f} m_n)")
        j=resfail[0]-firstact[0]; x2=resfail[2]
        scheme=sum((m[i+1]-m[i])*(1-(1+mu)/8) for i in range(firstact[0],resfail[0]))
        amax=min(a(nu) for nu,_ in letters)
        print(f"  if it is resonant again and again it spoils the good boxes after {j} generations; probability of this: scheme <= 2^-{scheme:.3g} = (largest action)^{scheme/amax:.4f}, "
              f"true order 2^-{(1-mu/8)*x2-amax:.3g} = (largest action)^{((1-mu/8)*x2-amax)/amax:.4f}")
    return weakmin,resfail
m0=10**21; m=gens(m0)
follow("six modes of size N=2",[(1,6)],m0,m)
follow("six modes of size N=2^(10^6)",[(1e6,6)],m0,m)
follow("six modes of size N=2^(10^9)",[(1e9,6)],m0,m)
follow("six modes of size N=2^(10^14)  (enters later)",[(1e14,6)],m0,m)
follow("two modes of size N, four of size N^(1/2), N=2^(10^9)",[(1e9,2),(0.5e9,4)],m0,m)
follow("two modes of size N, four of size N^(1/2), N=2^(10^14)",[(1e14,2),(0.5e14,4)],m0,m)
follow("four modes of size N, two of size N^(1/2), N=2^(10^9)",[(1e9,4),(0.5e9,2)],m0,m)
follow("four modes of size N=2^(10^14), modes 0,+1,-1 (four letters)",[(1e14,4),(0,4)],m0,m)
follow("four modes of size N=2^(10^9), modes 0,+1,-1 (four letters)",[(1e9,4),(0,4)],m0,m)
# scan
w=min((follow('',[(2**e,6)],m0,m,False)[0],e) for e in [x/4 for x in range(0,200)])
print("\nscan over N=2^(2^e), six equal modes: smallest weak exponent",w)
w=min((follow('',[(2**e,2),(2**e*r,4)],m0,m,False)[0],e,r) for e in range(0,50) for r in (0.5,0.6,0.7,0.8,0.9,0.99))
print("scan two modes N, four modes N^r: smallest weak exponent",w)
w=min((follow('',[(2**e,3),(2**e*r,3)],m0,m,False)[0],e,r) for e in range(0,50) for r in (0.5,0.6,0.7,0.8,0.9,0.99))
print("scan three modes N, three modes N^r: smallest weak exponent",w)
print("\nWINDOW of the exponents (alpha: units 2^{-alpha m}, u^-=2^{-2 alpha m}; r: good box 2^{-r m}; 0.99: activity)")
import itertools
def margins(al,r,rho=0.99,s=0.1):
    lam=(1+mu)*(1-mu/8)                               # divisor 2^{-lam m}
    weak=6*rho/2/(1+mu)-al-2*g                        # six letters of amplitude just below activity
    return dict(domain=al-lam, twist=2*r-lam-2*al, weak_minus_good=weak-r, removal=r-lam, prob=(1-(1+mu)/8)-s*(2*al+0.2)-s*r)
for al in (1.02,1.05,1.1,1.15,1.2,1.22,1.23,1.24):
    lo=al+(1+mu)*(1-mu/8)/2; hi=6*0.99/2/(1+mu)-al-2*g
    print(f"alpha={al}: r must lie in ({lo:.4f},{hi:.4f})", 'EMPTY' if hi<=lo else 'width %.4f'%(hi-lo), {k:round(v,4) for k,v in margins(al,(lo+hi)/2).items()})
print("text: alpha=1.2, r=1.725:",{k:round(v,5) for k,v in margins(1.2,1.725).items()})
