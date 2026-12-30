"""Constant chain of Lemma 4.5 with random admissible input constants (mpmath, because mu can be extremely small)."""
import mpmath as mp, random, math
mp.mp.dps=60; random.seed(7)
def run():
    c1=mp.mpf(random.uniform(.001,.125)); L1=mp.mpf(random.uniform(130,2000)); k0=mp.mpf(random.uniform(.01,.9)); cphi=mp.mpf(random.uniform(.05,.99)); c2=mp.mpf(random.uniform(.01,1)); CK=mp.mpf(random.uniform(1,50)); rst=mp.mpf(random.uniform(.01,.5))
    C2=8*L1+24; g0=c1/(320*L1)
    c3=c1/16; C3=CK*mp.log(CK/g0); c4=min(mp.mpf(1)/4,c2*c3/(40*C3*C2)); D=1+80*c3/(c4**2*mp.sqrt(cphi))
    Nst=mp.mpf(random.choice([1,5,100,10**6])); q=2*mp.ceil(5/(k0**2*cphi))
    Th=max(1,160*Nst*q*c3/c4**2)*mp.mpf(random.uniform(1,2)); mu=k0/16*mp.power(2,-Th); assert mu<k0/32*(1+mp.mpf(10)**-40) or Th==1
    de=c4**2*mu; assert de<mp.mpf(1)/16
    r=mp.mpf(random.uniform(float(rst),3)); 
    rho=mp.mpf(10)**random.randint(3,30)*(Nst*q/(de*rst)+1/(c1*mu)+1/(c3*rst*mu)); H=mu*rho; N=mp.floor(c3*r*H); assert N>=1
    s=de*r/8; p=2*mp.ceil(5*N/Th)
    assert 10*N/Th<=p<=10*N/Th+2
    assert 10*N/s<=80*c3*rho/c4**2*(1+mp.mpf(10)**-50)                       # (4.9)
    assert Nst*p*q/rho<=de*r/8 and s+Nst*p*q/rho<=de*r/4*(1+mp.mpf(10)**-50)  # support of m^vee
    r1=(mp.mpf(1)/2+2*de)*r; assert N/r1<=2*c3*H*(1+mp.mpf(10)**-50) and 9+N/r1<c1*H/2   # spectrum of a v misses Omega
    l=C2*mp.sqrt(H*rho); cost=C3*(1+5*de*r*l); gain=c2*N*mp.sqrt(de)
    assert abs(5*C3*de*r*l-5*C3*C2*c4*mp.sqrt(de)*r*H)<=mp.mpf(10)**-40*5*C3*de*r*l
    assert 5*C3*de*r*l<=c2*c3*mp.sqrt(de)*r*H/8*(1+mp.mpf(10)**-50)
    assert gain>=c2*c3*mp.sqrt(de)*r*H-1
    mloc=1-10*N*2*mp.pi**2*4*s**2/(10*N)**2; assert mloc>=mp.mpf(3)/4
    return float(mp.log10(mu))
v=[run() for _ in range(400)]
print("400 random constant sets: all inequalities of the proof of Lemma 4.5 hold; log10(mu) between",min(v),"and",max(v))
