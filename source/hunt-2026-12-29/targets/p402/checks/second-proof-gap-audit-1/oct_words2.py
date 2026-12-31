# Lemma 3.2 (b),(c),(d) for l=2, tau small enough for A0=4 (random sample of admissible pairs)
import numpy as np, math
rng=np.random.default_rng(11)
E=np.load('oct.npy'); a=E[:,0]; b=E[:,1]
c=1/np.conj(b)**2; q=a/np.conj(b); p=-np.conj(a)/np.conj(b)
A0=4.0; c0=1/(8*A0**2)
for tau in [2e-3,1e-3,5e-4]:
    I=np.where((np.abs(c)>=tau/A0)&(np.abs(c)<=A0*tau))[0]
    aa,bb,cc,qq,pp=a[I],b[I],c[I],q[I],p[I]; xg=qq/np.abs(qq); n=len(I)
    g1=rng.integers(0,n,400000); g2=rng.integers(0,n,400000)
    adm=np.abs(xg[g2]-pp[g1])>=2*c0; g1=g1[adm]; g2=g2[adm]
    A=aa[g1]*aa[g2]+bb[g1]*np.conj(bb[g2]); B=aa[g1]*bb[g2]+bb[g1]*np.conj(aa[g2])
    with np.errstate(all='ignore'):
        C=1/np.conj(B)**2; Q=A/np.conj(B); P=-np.conj(A)/np.conj(B)
    X=qq[g1]-cc[g1]/(xg[g2]-pp[g1])
    m=[]
    for k in rng.integers(0,len(g1),400):       # multiplicity of the product
        A1=np.conj(aa)*A[k]-bb*np.conj(B[k]); B1=np.conj(aa)*B[k]-bb*np.conj(A[k])
        with np.errstate(all='ignore'):
            c1=1/np.conj(B1)**2; q1=A1/np.conj(B1); x1=q1/np.abs(q1)
        m.append(((np.abs(c1)>=tau/A0)&(np.abs(c1)<=A0*tau)&(np.abs(x1-pp)>=2*c0)).sum())
    print("tau=%g #S=%d: |c_gg'|/tau^2 in [%.3f,%.0f] ; max|q_gg'-q_g1|/tau=%.0f ; max|p_gg'-p_g2|/tau=%.0f ; max|X-q_gg'|/tau^2=%.0f ; min|q_g2-p_g1|=%.4f ; max multiplicity %d"%(tau,n,(np.abs(C)/tau**2).min(),(np.abs(C)/tau**2).max(),(np.abs(Q-qq[g1])/tau).max(),(np.abs(P-pp[g2])/tau).max(),(np.abs(X-Q)/tau**2).max(),np.abs(qq[g2]-pp[g1]).min(),max(m)))
