"""Audit A: Gaussian part of (V1): log E exp(b0*int chi(|d_x P_{<=K}phi|^2+K^2|P_{>K}phi|^2)) under g_L (complex field), exact determinant.
Should be <= C1*K*|supp chi| with C1 independent of K, positions, number of intervals. Not a proof."""
import numpy as np, morawetz_identity as mi
rng=np.random.default_rng(5)
b0=1/14
for Lp in (4,8):
    for K in (4,8,16):
        nmax=int(6*K*Lp); n=np.arange(-nmax,nmax+1); xi=n/Lp
        m=mi.rho(xi/K)
        rows=[]
        for (num,ell) in ((1,2*np.pi*Lp*0.99),(1,1.0/K),(4,1.0/K),(4,4.0/K),(12,1.0/K),(12,0.25/K)):
            if num*ell>2*np.pi*Lp: continue
            # intervals at random separated positions
            pos=np.sort(rng.uniform(0,2*np.pi*Lp-ell,num))
            # Fourier matrix of chi: (1/(2 pi L)) int chi e^{-i(a-b)x}
            dif=(n[:,None]-n[None,:])/Lp
            chi=np.zeros_like(dif,dtype=complex)
            M=4096*4; xs=np.arange(M)*2*np.pi*Lp/M; ind=np.zeros(M,bool)
            for q in pos: ind|=(xs>=q)&(xs<q+ell)
            supp=ind.mean()*2*np.pi*Lp
            if supp==0: continue
            ch=np.fft.fft(ind.astype(float))/M
            chi=ch[(n[:,None]-n[None,:])%M]
            c=1/np.sqrt(1+xi**2)
            A=(xi*m*c); B=(K*(1-m)*c)
            T=A[:,None]*chi*A[None,:]+B[:,None]*chi*B[None,:]
            ev=np.linalg.eigvalsh((T+T.conj().T)/2)
            # complex field: phi=phi1+i phi2, each real with density exp(-1/2(...)) -> log E = -sum log(1-2 b0 lam)
            val=-np.sum(np.log(1-2*b0*ev))
            rows.append((num,round(ell*K,2),round(val/(K*supp),4),round(ev.max(),3)))
        print('L=',Lp,'K=',K,' (number of intervals, ell*K, logE/(K|supp|), max eigenvalue):',rows)
