import numpy as np
from toy import params
from toy_excess import solve_half, S_f
R=0.5; th=0.7; e=np.array([np.cos(th),np.sin(th)])
A=[(1+R*e[0]),(1+R*e[1])]; fe=-sum(A)
for kap,eta1,eta2,s in [(0.001,0,0,0),(0.001,0.4,-0.3,0.7),(0.05,0.4,-0.3,0.7),(0.05,0.0,0.0,0.7)]:
    par=params(kap=kap,eta1=eta1,eta2=eta2,s=s)
    X0=np.array([np.pi/2,np.pi/2])/kap
    for (T,n) in [(60,1500),(60,6000),(60,24000),(30,24000)]:
        Sp,z,sig,Hv=solve_half((0,*X0),e,par,R,+1,T=T,n=n)
        print(f"kap={kap} eta=({eta1},{eta2}) s={s} T={T} n={n}: S+={Sp:.8f}  S(f_e)/2={S_f(fe,par)/2:.8f}  H-E={np.abs(Hv-R*R/2).max():.1e} max|Q|={np.abs(z[:,4]).max():.2e}")
par=params(eps0=0.0)
for (T,n) in [(60,1500),(60,6000)]:
    Sp,z,sig,Hv=solve_half((0,0,0),e,par,R,+1,T=T,n=n)
    print("eps0=0:",Sp,S_f(0,par)/2)
