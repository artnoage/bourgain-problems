# Theorem 5: exact double well, 80 digits
import mpmath as mp
mp.mp.dps=80
def top2(la,l,k):
    n=2*l+2*k-1; v=[la]*l+[-la]*(2*k-1)+[la]*l
    # Sturm bisection for the two largest eigenvalues
    def above(E):       # number of eigenvalues > E
        c=0; r=None
        for x in v:
            r=E-x-(0 if r is None else 1/r)
            if r==0: r=mp.mpf(10)**(-70)
            if r<0: c+=1
        return c
    def eig(i):         # i-th largest
        lo,hi=-2-la,2+la
        for _ in range(250):
            m=(lo+hi)/2
            if above(m)>=i: lo=m
            else: hi=m
        return (lo+hi)/2
    return eig(1),eig(2),n
for la,l in [(mp.mpf(1)/4,6),(mp.mpf('0.109'),10),(mp.mpf(1),3)]:
    mub=la+2*mp.cos(mp.pi/(l+1)); s=mub+la
    if s<=2: print("mu+la<=2"); continue
    rl=(s+mp.sqrt(s*s-4))/2; s0=2+2*la; r0=(s0+mp.sqrt(s0*s0-4))/2
    print(f"la={mp.nstr(la,5)} l={l}: mubar={mp.nstr(mub,8)} rho_l={mp.nstr(rl,8)} rho_0={mp.nstr(r0,8)}  2^(2/3)={mp.nstr(mp.mpf(2)**(mp.mpf(2)/3),8)}")
    for k in (2,5,10,15,20,25):
        m1,m2,n=top2(la,l,k)
        print(f"   k={k:2d} n={n}: mu1-mu2={mp.nstr(m1-m2,6)}  (mu1-mu2)*rho_l^(2k)={mp.nstr((m1-m2)*rl**(2*k),6)}  mu2-mubar={mp.nstr(m2-mub,4)}  mu1<=2+la:{m1<=2+la}")
print("threshold: (2^(2/3)+2^(-2/3))/2-1 =",mp.nstr((mp.mpf(2)**(mp.mpf(2)/3)+mp.mpf(2)**(-mp.mpf(2)/3))/2-1,12))
