import numpy as np, mpmath as mp
exec(open('second-proof-check1.py').read().split("# check 1")[0])
rng = np.random.default_rng(1)
cnt=0
for trial in range(4000):
    lam = rng.choice([0.2, 0.45, 1.0, 2.0])
    n = int(rng.integers(4, 60))
    V = rng.choice([-1, 1], n)
    ev = np.linalg.eigvalsh(H(lam, V))
    k = int(rng.integers(0, n-1))
    a, b = ev[k], ev[k+1]
    w = b-a
    if w < 1e-8: continue
    I = (a-1e-3*w, b+1e-3*w)
    j = int(rng.integers(0, n+1))
    # exact count: rotation of theta^-_j over I = pi*(number of ev of the box [1..j-1] (zeros of u_j) in I) + boundary part, use lifted Pruefer via Sturm counts
    def lifted_left(E, j):
        # number of zeros-based lift: theta^-_j = arccot(u_{j+1}/u_j) - pi*#{ev of H_[1,j-1] < E}, decreasing in E
        if j==0: return 0.0
        u=[mp.mpf(0),mp.mpf(1)]
        for v in V[:j]: u.append((mp.mpf(E)-mp.mpf(lam)*int(v))*u[-1]-u[-2])
        # sign changes count of u_1..u_j gives # ev of H_[1,j-1] ABOVE E
        # number of ev of H_[1,j-1] below E = number of sign agreements
        c=0
        for i in range(1,j):
            if u[i+1]*u[i]>0: c+=1
        th=mp.atan2(u[j],u[j+1]) % mp.pi
        return th - mp.pi*c
    def lifted_right(E, j):
        Vr=V[::-1]; jj=n-j
        if jj==0: return 0.0
        u=[mp.mpf(0),mp.mpf(1)]
        for v in Vr[:jj]: u.append((mp.mpf(E)-mp.mpf(lam)*int(v))*u[-1]-u[-2])
        c=0
        for i in range(1,jj):
            if u[i+1]*u[i]>0: c+=1
        th=mp.atan2(u[jj],u[jj+1]) % mp.pi
        return th - mp.pi*c
    mp.mp.dps=60
    s1=lifted_left(I[0],j)-lifted_left(I[1],j)
    s2=lifted_right(I[0],j)-lifted_right(I[1],j)
    cnt+=1
    if s1<0 or s2<0 or s1+s2<mp.pi-mp.mpf(10)**(-9):
        print("VIOLATION",trial,lam,n,j,w,s1/mp.pi,s2/mp.pi)
    if cnt>1500: break
print("exact lifted check: trials",cnt)
