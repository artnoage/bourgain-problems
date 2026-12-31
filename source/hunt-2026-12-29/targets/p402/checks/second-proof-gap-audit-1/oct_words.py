# Lemma 3.2 (b),(c),(d),(e) and the partition identity (3.9) for l=2 on the genus-2 surface group
import numpy as np, math
from collections import Counter
E=np.load('oct.npy'); a=E[:,0]; b=E[:,1]
c=1/np.conj(b)**2; q=a/np.conj(b); p=-np.conj(a)/np.conj(b)
A0=4.0; c0=1/(8*A0**2)
for tau in [3e-2,1e-2]:
    I=np.where((np.abs(c)>=tau/A0)&(np.abs(c)<=A0*tau))[0]
    aa,bb,cc,qq,pp=a[I],b[I],c[I],q[I],p[I]; xg=qq/np.abs(qq)          # nearest point of the unit circle
    print('tau=%g  #S=%d  max|x_g-q_g|/tau=%.2f'%(tau,len(I),np.abs(xg-qq).max()/tau))
    # partition of unity chi_g on the circle and Sum_g int w_g f(g.) dmu = int f dmu, mu = dtheta/2pi, delta=1
    psi=lambda t: np.minimum(1,np.maximum(0,2-np.abs(t)))
    th=2*np.pi*(np.arange(20000)+.5)/20000; z=np.exp(1j*th)
    f=lambda w: np.real(w**3)+np.imag(w)**2+0.3*np.real(w)
    def den(w):
        s=np.zeros(w.shape)
        for k in range(len(I)): s+=psi((w-qq[k])/(A0*tau))
        return s
    dz=den(z); print('   denominator of chi in [%.2f,%.2f]'%(dz.min(),dz.max()))
    tot=0; mx=0; mn=9
    for k in range(len(I)):
        gz=qq[k]-cc[k]/(z-pp[k]); gp=np.abs(cc[k]/(z-pp[k])**2)
        w=psi((gz-qq[k])/(A0*tau));
        nz=w>0
        w[nz]=w[nz]/den(gz[nz])*gp[nz]
        tot+=np.mean(w*f(gz)); mx=max(mx,w.max()/tau);
        if nz.any(): mn=min(mn,np.abs(z[nz]-pp[k]).min())
    print('   sum_g int w_g f(gz)dmu=%.8f, int f dmu=%.8f; max w_g/tau=%.1f; min|z-p_g| on supp w_g=%.3f (claimed >= 1/(2A0^2)=%.3f)'%(tot,np.mean(f(z)),mx,mn,1/(2*A0**2)))
    # words of length two
    G1,G2=np.meshgrid(np.arange(len(I)),np.arange(len(I)),indexing='ij')
    adm=np.abs(xg[G2]-pp[G1])>=2*c0
    g1=G1[adm]; g2=G2[adm]
    A=aa[g1]*aa[g2]+bb[g1]*np.conj(bb[g2]); B=aa[g1]*bb[g2]+bb[g1]*np.conj(aa[g2])
    C=1/np.conj(B)**2; Q=A/np.conj(B)
    print('   admissible pairs %d, |c_gg\'|/tau^2 in [%.3f,%.1f], max|q_gg\'-q_g|/tau=%.1f'%(len(g1),(np.abs(C)/tau**2).min(),(np.abs(C)/tau**2).max(),(np.abs(Q-qq[g1])/tau).max()))
    sg=np.where((A.real<-1e-7)|((np.abs(A.real)<1e-7)&(A.imag<0)),-1,1); A=A*sg; B=B*sg
    keys=Counter(zip(np.round(A.real,2),np.round(A.imag,2),np.round(B.real,2),np.round(B.imag,2)))
    print('   largest number of admissible pairs with the same product: %d ; number of pairs * tau^2 = %.1f'%(max(keys.values()),len(g1)*tau**2))
    X=qq[g1]-cc[g1]/(xg[g2]-pp[g1]); print('   (d): max |X_g-q_g|/tau^2 = %.1f'%((np.abs(X-Q)/tau**2).max()))
