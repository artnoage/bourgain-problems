import mpmath as mp
mp.mp.dps=20
a,b=mp.mpf(1)/3,mp.mpf(2)/3
F=lambda T: mp.hyp2f1(a,b,1,mp.mpc(1+T*T,mp.mpf(10)**(-30)))
P=lambda T: mp.sqrt(3)/2*mp.hyp2f1(a,b,1,-T*T)
dRe=lambda T: -(mp.gamma(b)*mp.gamma(a))/(2*mp.pi)*mp.hyp2f1(mp.mpf(4)/3,b,1,-T*T)   # -(1/2pi) int t^{-1/3}(1-t)^{-2/3}(1+T^2 t)^{-4/3} dt
# formula for d Re Gamma/dT versus -(2/3 P + T P')
for T in (mp.mpf('.3'),mp.mpf(2),mp.mpf(11)):
    print("T",T,"-(2P/3+TP')=",mp.nstr(-(2*P(T)/3+T*mp.diff(P,T)),12)," formula:",mp.nstr(dRe(T),12))
tv=mp.quad(lambda x: -dRe(mp.exp(x))*mp.exp(x),[-60,-20,-5,0,5,20,60,140])
print("total variation:",mp.nstr(tv,12))
G=lambda T: mp.mpf(1)/2+mp.quad(dRe,[0,.1,1,10,T]) if T>10 else mp.mpf(1)/2+mp.quad(dRe,[0,T])
for T in (1,10,100,1000,10**5): print("Re Gamma at T=",T,mp.nstr(G(mp.mpf(T)),10))
# independent: Abel summation of the series at phi
F_,g=[1.0],[0.0]
import numpy as np
L=200000; F_=np.zeros(L+1); g=np.zeros(L+1); F_[0]=1
for l in range(1,L+1):
    A=lambda a_,i:a_[i] if i>=0 else 0.0
    F_[l]=(-((l-1)**2-2*(l-1)-8/9)*A(F_,l-1)+((l-2)**2+2*(l-2)-8/9)*A(F_,l-2)+(l-3)**2*A(F_,l-3))/l**2
    g[l]=(4/3*A(F_,l-1)-l*F_[l]+(l-2)*A(F_,l-2)-2*(l-1)*A(g,l-1)-(l-2)*A(g,l-2))/l
l=np.arange(L+1)
for T in (1.0,3.0,10.0):
    ph=2*np.arctan(T); w=(1-1e-4)*np.exp(1j*ph); print("series, T=",T,"Gamma=",np.round((g*w**l).sum(),5)," Im F=",round((F_*w**l).sum().imag,5),"P=",mp.nstr(P(T),6))
