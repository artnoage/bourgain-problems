# absolute sum of the first step: S = sum_{|k|=4} |sum k_n/a_n| / |k.n^2| * prod sqrt(a) (bound for |{E,F_{-1}}| at |u_n|=sqrt(a_n)), with and without the cancellation
import numpy as np
for th in (0.3,0.45,0.6):
    for N in (10,20,40,80,160,320):
        lam0=2.0; n=np.arange(-N,N+1); L=2*lam0+2*np.abs(n)**th   # 1/a_n = exp(L)
        S=Sw=0.
        # k = e_a+e_b-e_c-e_d, a+b=c+d, c not in {a,b}; k.n^2 = -2(c-a)(c-b)
        for ia,a in enumerate(n):
            c=n[None,:]; b=n[:,None]; d=a+b-c
            ok=(np.abs(d)<=N)&(c!=a)&(c!=b)
            idd=np.clip(d+N,0,2*N)
            La=L[ia]; Lb=L[:,None]; Lc=L[None,:]; Ld=L[idd]
            top=np.maximum(np.maximum(La,Lb),np.maximum(Lc,Ld))
            num=np.exp(La-top)+np.exp(Lb-top)-np.exp(Lc-top)-np.exp(Ld-top)
            numa=np.exp(La-top)+np.exp(Lb-top)+np.exp(Lc-top)+np.exp(Ld-top)
            div=np.where(ok,np.abs(2.0*(c-a)*(c-b)),1.0)
            pr=np.exp(top-0.5*(La+Lb+Lc+Ld))*ok/div
            S+=(np.abs(num)*pr).sum()/4; Sw+=(numa*pr).sum()/4
        print(f'theta={th} N={N:3d}: with cancellation {S:.4f}   without {Sw:.4f}')
