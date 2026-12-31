# (iv) of Theorem 14: limit of the change of E_4 from (40.17), direct summation, own code
from mpmath import mp, mpf, sqrt
mp.dps=40
def prof(kappa,mud,muy,jmax=110):
    g={}
    for j in range(jmax):
        c=2*j; r=mpf(2)**-j
        for base,p in ((24*c+1,mud*r),(24*c+13,(muy/2 if j<=1 else 0))):
            for a,s in ((0,1),(4,1),(7,1),(11,1),(1,-1),(2,-1),(9,-1),(10,-1)):
                g[base+a]=kappa*((12 if a in(4,7) else 6)*r+2*s*p)
    return g
def E4(g):
    n1=max(g); S=mpf(0); a=b=c=mpf(0)
    for n in range(n1,0,-1):
        S+=g.get(n,0); a+=mpf(n)**3*g.get(n,0); b+=(n-mpf(1)/2)*S*S; c+=S**3
    return a-3*b+c
for k in (mpf(1)/10,mpf(1),mpf(3)):
    d=E4(prof(k,sqrt(mpf(6)/11),sqrt(mpf(6)/11)))-E4(prof(k,sqrt(3)/2,mpf(0)))
    print(mp.nstr(k,3),mp.nstr(d,20),mp.nstr(-(4320*k**2+14580*k**3)/11,20))
