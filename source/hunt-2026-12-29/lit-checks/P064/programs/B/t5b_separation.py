import random, sys
exec(open('t5_separation.py').read().split("run('squares',36")[0])
from collections import Counter
def run2(kind,Q,R,sample,gs):
    fam=Fam(kind); byq={}
    for n in range(1,Q+1):
        if fam.allowed(n): byq[n]=[F(c,n) for c in range(n) if gcd(c,n)==1]
    D={}
    used=Counter(); maxerr=0; nz=0; tot=0; maxmult=0
    while tot<sample:
        g0_=random.choice(gs); mult=[n for n in byq if n%g0_==0]
        xi=random.choice(byq[random.choice(mult)]); lam=random.choice(byq[random.choice(mult)])
        a,b=xi.denominator,lam.denominator; q=((xi-lam)%1).denominator
        if not (R<=q<2*R) and random.random()<.8: continue
        tot+=1
        lhs=fam.Gamma(xi-lam) if R<=q<2*R else 0
        xc,lc=comps(xi),comps(lam); rhs=0; cnt=0
        for g in range(1,min(a,b)+1):
            if a%g or b%g: continue
            if g not in D: D[g]=datas(g)
            bstar=1
            for p in fac(b):
                if g%p: bstar*=p
            if gcd(a,bstar)!=1: continue
            for data in D[g]:
                g0=1
                for (p,ep,case,c,j) in data:
                    if case==3: g0*=p**(ep-j)
                if not (F(R*g*g0,b)<=a<F(2*R*g*g0,b)): continue
                L=Lw(fam,a,xc,g,data)
                if L==0: continue
                M=Mw(fam,b,lc,g,data)
                if M==0: continue
                cnt+=1; rhs+=L*M
                assert g==gcd(a,b) and q*g*g0==a*b
                for (p,ep,case,c,j) in data: used[(case, 'j=0' if j==0 else ('j<e' if (j is not None and j<ep) else ('j=e' if j is not None else '')))]+=1
        assert cnt<=1
        maxerr=max(maxerr,abs(lhs-rhs)); nz+=abs(lhs)>1e-12
    print(kind,"orders<=",Q,"R=",R,"pairs",tot,"nonzero",nz,"max err %.1e"%maxerr,dict(used))
run2('squares',72,24,2500,[4,8,9,12,16,18,24,36])
run2('squares',100,30,1500,[9,25,16,27,20,45,50])
run2('cubic',110,30,2500,[6,10,15,30,5,7,35])
