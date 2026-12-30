import mpmath as mp, random
mp.mp.dps=60; random.seed(11); pi=mp.pi
def F(v,E,t):
    k=mp.floor(t/pi+mp.mpf(1)/2); t0=t-k*pi
    return k*pi+mp.atan2(max(mp.cos(t0),0),(E-v)*mp.cos(t0)-mp.sin(t0))
worst=0
for tr in range(60):
    n=random.randint(8,14); la=random.choice([mp.mpf(3),mp.mpf(3)/2,mp.mpf(7)/10])
    vs=[la*random.choice([-1,1]) for _ in range(n)]
    H=mp.matrix(n,n)
    for i in range(n):
        H[i,i]=vs[i]
        if i+1<n: H[i,i+1]=H[i+1,i]=1
    ev=mp.eigsy(H,eigvals_only=True)
    E=ev[random.randrange(n)]
    th=[mp.mpf(0)]
    for v in vs: th.append(F(v,E,th[-1]))
    ph=[pi/2]
    for v in reversed(vs): ph.append(pi/2-F(v,E,pi/2-ph[-1]))
    ph=ph[::-1]
    d=max(abs((ph[j]-th[j])/pi-mp.nint((ph[j]-th[j])/pi)) for j in range(n+1))
    worst=max(worst,d)
print("(2.3) at eigenvalues, 60 digits: worst deviation",mp.nstr(worst,5))
