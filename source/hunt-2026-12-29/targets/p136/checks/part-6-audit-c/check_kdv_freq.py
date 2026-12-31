# frequencies of small oscillations (mode n) around a small cnoidal wave (mode m=1) of u_t=6uu_x-u_xxx on R/Z.
# claims: no term linear in I_1 for n>=2 (so no mixed terms in (36.4)); the quadratic term decays like n^{-3}: omega_n-(2 pi n)^3 ~ 4<u^3>/(2 pi n)^3
import numpy as np
from mpmath import mp
Nf=24
k=2*np.pi*np.arange(-Nf,Nf+1)
def conv(a,b):
    c=np.convolve(a,b); m=(len(c)-1)//2; return c[m-Nf:m+Nf+1]
def wave(a):
    # u(x+ct), c u'=6uu'-u''' , c u = 3u^2 - u'' - 3<u^2>, coefficient of cos(2 pi x) equal to a
    u=np.zeros(2*Nf+1); u[Nf+1]=u[Nf-1]=a/2; c=(2*np.pi)**2
    for it in range(200):
        s=3*conv(u,u); s[Nf]=0
        c=(s[Nf+1]+k[Nf+1]**2*u[Nf+1])/u[Nf+1]
        new=s.copy()
        for j in range(2*Nf+1):
            if abs(j-Nf)>=2: new[j]=s[j]/(c-k[j]**2)
        new[Nf]=0;new[Nf+1]=new[Nf-1]=a/2
        if np.abs(new-u).max()<1e-18: break
        u=new
    return u,c
for a in (0.5,1.0,2.0):
    u,c=wave(a)
    # linearisation in the frame y=x+ct:  w_t = d_y[(6u - d_y^2 - c) w]
    M=np.zeros((2*Nf+1,2*Nf+1),complex)
    for i in range(2*Nf+1):
        for j in range(2*Nf+1):
            d=i-j
            val=6*u[Nf+d] if abs(d)<=Nf else 0
            if i==j: val+=k[j]**2-c
            M[i,j]=1j*k[i]*val
    ev=np.linalg.eigvals(M).imag
    u3=conv(conv(u,u),u)[Nf].real
    out=[]
    for n in range(2,9):
        Om=(2*np.pi*n)**3-c*2*np.pi*n
        w=ev[np.argmin(np.abs(ev-Om))]
        dw=w+c*2*np.pi*n-(2*np.pi*n)**3
        out.append((n,dw,4*u3/(2*np.pi*n)**3))
    I1=2*(a/2)**2/(2*np.pi)/2*2   # |c_1|^2 = 2 pi I_1 -> I_1=(a/2)^2/(2 pi)
    I1=(a/2)**2/(2*np.pi)
    print("a=%.2f I_1=%.3e  omega_1-(2pi)^3 = %.6e  (-6 I_1 = %.6e)   <u^3>=%.4e  -(3/8)a^4/K^2=%.4e"%(a,I1,c*2*np.pi-(2*np.pi)**3,-6*I1,u3,-0.375*a**4/(2*np.pi)**2))
    for n,dw,pr in out: print("   n=%d  domega=%.6e  4<u^3>/(2 pi n)^3=%.6e  ratio %.4f   domega/I_1=%.2e  domega/I_1^2=%.4e"%(n,dw,pr,dw/pr,dw/I1,dw/I1**2))
