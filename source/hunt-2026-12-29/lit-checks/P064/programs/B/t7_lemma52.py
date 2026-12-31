# Tests of Lemma 5.2: ||K_{p^e}||_1 <= 2 rho(p^e), (5.9), multiplicativity of K_b, (5.8).
import numpy as np
from math import gcd, floor, ceil
from sympy import factorint, primerange
def ev(co,n,mod):
    v=0
    for c in co: v=(v*n+c)%mod
    return v
def polyval(co,q):
    n=np.arange(q,dtype=object); v=np.zeros(q,dtype=object)
    for c in co: v=(v*n+c)%q
    return v.astype(np.int64)
def Gam(co,b):
    v=polyval(co,b); cnt=np.bincount(v,minlength=b).astype(float)
    return np.fft.fft(cnt).conj()/b         # index a: b^{-1} sum e(a P(n)/b)
def K(co,b):
    G=Gam(co,b); a=np.arange(b); mask=np.array([gcd(int(x),b)==1 for x in a]); G=np.where(mask,G,0)
    return np.fft.fft(G)/b                   # sum_t K(t) e(ta/b) = G(a)  -> K(t)= b^{-1} sum_a G(a) e(-ta/b)
def deriv(co):
    d=len(co)-1; return [c*(d-i) for i,c in enumerate(co[:-1])]
def rho(co,p,e):
    r=e//2; q=p**r; dv=polyval(deriv(co),q) if q>1 else np.zeros(1,dtype=np.int64)
    return float((dv%q==0).sum())/q
def val(n,p):
    k=0
    while n%p==0: n//=p;k+=1
    return k
polys={'n^2':[1,0,0],'n^3':[1,0,0,0],'n^3+n':[1,0,1,0],'2n^3+3n^2':[2,3,0,0],'6n^2+4n+1':[6,4,1],'n^4':[1,0,0,0,0],'n^4-2n^2':[1,0,-2,0,0],'12n^3+18n^2+5':[12,18,0,5],'n^5+5n':[1,0,0,0,5,0]}
for name,co in polys.items():
    d=len(co)-1; m=d-1; lead=deriv(co)[0]; w1=0; w2=0; bad=0
    for p in list(primerange(2,60)):
        e=2
        while p**e<=60000:
            k1=np.abs(K(co,p**e)).sum(); rh=rho(co,p,e); w1=max(w1,k1/(2*rh) if rh>0 else (0 if k1<1e-9 else 9e9))
            v=val(lead,p); r=e//2
            if r>v:
                bd=m*p**(-ceil((r-v)/m)); w2=max(w2,rh/bd)
            e+=1
    # multiplicativity
    err=0
    for b1,b2 in ((4,9),(8,25),(27,49),(16,81),(9,25)):
        K1,K2,K12=K(co,b1),K(co,b2),K(co,b1*b2); t=np.arange(b1*b2)
        err=max(err,np.abs(K12-K1[t%b1]*K2[t%b2]).max())
    # omega_P(b) b^c for powerful b <= 2e5 and the sums (5.8)
    Z=200000; c=1/(8*(d-1)); om={1:1.0}
    pw=[1]; 
    from itertools import count
    powerful={1:1.0}
    for p in primerange(2,int(Z**.5)+1):
        new=dict(powerful); e=2
        while p**e<=Z:
            w=2*rho(co,p,e)
            for b,x in powerful.items():
                if b*p**e<=Z: new[b*p**e]=x*w
            e+=1
        powerful=new
    sup=max(x*b**c for b,x in powerful.items()); arg=max(powerful,key=lambda b:powerful[b]*b**c)
    sums=[]
    for s in (1,2,4,16,36,64,144,900):
        sums.append(sum(x for b,x in powerful.items() if b%s==0)*s**c)
    print(f"{name:14s} max |K|_1/(2rho)={w1:.4f}  max rho/bound(5.9)={w2:.4f}  mult.err={err:.1e}  sup omega b^c={sup:.2f} at b={arg}; s^c*sum_(s|b<=Z) omega: "+" ".join("%.1f"%z for z in sums))
