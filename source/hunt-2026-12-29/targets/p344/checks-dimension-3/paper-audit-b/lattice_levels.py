# Level sets for the extremal lattice example: F(x,t)=N^-1 sum_{k in [0,N)^2} e(k.x+|k|^2 t) (mass m=1, mean energy 1).
# Report alpha^4 |{|F|>alpha}| / E for dyadic alpha (E=1 is the mean of |F|^2): it stays bounded, so |{..}| ~ alpha^-4 E, far below alpha^(-p-c1) E for p<4.
import numpy as np
import sys
for N in ([int(a) for a in sys.argv[1:]] or (8,16,32,64)):
    nx=4*N; nt=4*N*N
    k=np.arange(N); E1=np.exp(2j*np.pi*np.outer(np.arange(nx)/nx,k))
    al=2.0**np.arange(0,np.log2(N)+0.01,0.5); cnt=np.zeros(len(al)); m2=0; m4=0
    for t0 in range(nt):
        S=np.abs(E1@np.exp(2j*np.pi*((k*k)%(nt)*t0%nt)/nt)); S=np.sort(S)
        m2+=(S**2).mean()**2; m4+=(S**4).mean()**2
        for a_i,a in enumerate(al):
            thr=a*N/np.maximum(S,1e-300); cnt[a_i]+=(nx-np.searchsorted(S,thr,side='right')).sum()/nx**2
    print("N",N,"E",round(m2/nt/N**2,4),"L4^4",round(m4/nt/N**4,3)," alpha^4*measure:",np.round(cnt/nt*al**4,3))
