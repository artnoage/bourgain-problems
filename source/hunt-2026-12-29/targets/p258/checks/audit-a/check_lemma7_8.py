# Lemma 7 / Lemma 8 on the Moebius potential, high precision (illustration and check of the bookkeeping, not proof)
import mpmath as mp, numpy as np
mp.mp.dps=700
N=6000
mu=[1]*(N+1); isp=[True]*(N+1)
for p in range(2,N+1):
    if isp[p]:
        for j in range(p,N+1,p):
            if j>p: isp[j]=False
            mu[j]*=-1
        for j in range(p*p,N+1,p*p): mu[j]=0
for E in (mp.mpf('0.7'),mp.mpf('-1.3'),mp.mpf('2.3')):
    w=[(mp.mpf(1),mp.mpf(0))]; z=[(mp.mpf(0),mp.mpf(1))]     # (psi(n+1),psi(n)); z_0 = J w_0 = (0,1)
    for n in range(1,N+1):
        a=E-mu[n]
        x=w[-1]; w.append((a*x[0]-x[1],x[0])); y=z[-1]; z.append((a*y[0]-y[1],y[0]))
    R=[mp.sqrt(x[0]**2+x[1]**2) for x in w]
    alpha=[(w[n][0]*z[n][0]+w[n][1]*z[n][1])/R[n]**2 for n in range(N+1)]
    al=alpha[N]
    M=1+abs(E)+1
    ok=all(abs(alpha[n]-alpha[n-1])<=M/(R[n-1]*R[n])*(1+mp.mpf(10)**-20) for n in range(1,2000))
    nn=2500
    U=[(z[n][0]-al*w[n][0], z[n][1]-al*w[n][1]) for n in range(nn+1)]
    prod=[mp.sqrt(U[n][0]**2+U[n][1]**2)*R[n] for n in range(nn+1)]
    det=max(abs(w[n][0]*U[n][1]-w[n][1]*U[n][0]-1) for n in range(nn+1))
    print("E=%s: alpha step bound (2.5) ok: %s; det=1 err %s; max_n |U_n|R(n) = %s (n<=%d; text: C n^15); log R(%d)/%d=%s"%(mp.nstr(E,4),ok,mp.nstr(det,3),mp.nstr(max(prod),6),nn,nn,nn,mp.nstr(mp.log(R[nn])/nn,5)))
    # boundary condition: u(0)=t u(1); U_0=(u(1),u(0))
    t=U[0][1]/U[0][0]
    n0=1500
    H=np.diag(np.array(mu[1:n0+1],dtype=float))+np.diag(np.ones(n0-1),1)+np.diag(np.ones(n0-1),-1); H[0,0]+=float(t)
    ev=np.linalg.eigvalsh(H); d=np.abs(ev-float(E)).min()
    print("    t = u(0)/u(1) = %.8f; distance of E to the spectrum of the truncated H_t (size %d): %.2e"%(float(t),n0,d))
rng=np.random.default_rng(1)
n0=4000
for t in rng.normal(size=3)*2:
    H=np.diag(np.array(mu[1:n0+1],dtype=float))+np.diag(np.ones(n0-1),1)+np.diag(np.ones(n0-1),-1); H[0,0]+=t
    ev,vec=np.linalg.eigh(H)
    ipr=1/np.sum(vec**4,axis=0); print("t=%.3f: participation ratios of all eigenvectors of the truncation, size %d: median %.1f, 99%% quantile %.1f, max %.1f"%(t,n0,np.median(ipr),np.quantile(ipr,.99),ipr.max()))
