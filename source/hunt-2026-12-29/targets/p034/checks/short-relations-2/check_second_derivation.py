"""Second derivation of the count in 4.2(d) by a generating function.
 W_rho(A)=sum over relations m of A (coefficients in {-2..2}, m!=0) of rho^{|m|},  0<rho<=1.
 (i)   1+E W_rho = int prod_n (1+q_n v(nx)) dx,  v(y)=2 rho cos y+2 rho^2 cos 2y      (exact)
 (ii)  if q_n<=4/9:  E W_rho <= 1/2 e^{||g||} int g^2,  g=sum q_n v(nx);  ||g||<=4 rho S, int g^2 <= 8 rho^2 qmax S, S=sum q_n
 (iii) E #{relations of length<=s} <= rho^{-s} E W_rho; with rho=s/x, x=4S: <= (s^2/x) qmax (ex/s)^s"""
import numpy as np, math, subprocess
from check_42d_lib import dp
rng=np.random.default_rng(11)
def grid_sum(ms,c,M):
    F=np.zeros(M); np.add.at(F,ms%M,c); return np.fft.fft(F).real
def EW(ms,q,rho,M):
    # log of the product by the Fourier series of log(1+q v(t))
    t=2*np.pi*np.arange(512)/512; v=2*rho*np.cos(t)+2*rho**2*np.cos(2*t)
    V=np.log1p(q[:,None]*v[None,:]); C=np.fft.rfft(V,axis=1).real/512; C[:,1:]*=2
    S=np.zeros(M)
    for j in range(0,200): S+=grid_sum(ms*j,C[:,j],M)
    g=grid_sum(ms,2*rho*q,M)+grid_sum(2*ms,2*rho**2*q,M)
    return np.exp(S).mean()-1, np.abs(g).max(), (g**2).mean(), np.exp(g).mean()-1
print('n, profile, rho | E W by quadrature | by DP up to length 8 (a lower bound) | int(e^g-1) | 1/2 e^{|g|} int g^2 | 4 rho^2 qmax S e^{4 rho S}')
ok=True
for n in (120,250):
    lo=math.isqrt(n)+1; ms=np.arange(lo,n+1)
    for name,f in (('flat',lambda m:0*m+1.0),('1/m',lambda m:1.0/m),('random',lambda m:rng.random(len(m)))):
        w=f(ms.astype(float)); S0=1.5*math.log(n); q=np.minimum(4/9,w*S0/w.sum()); S=q.sum(); qm=q.max()
        D=dp(lo,n,8,q)
        for rho in (0.02,0.05,0.1,0.2,0.5):
            M=1<<17
            e,gs,g2,eg=EW(ms,q,rho,M)
            d=sum(v*rho**L for (l,L),v in D.items())
            b1=.5*math.exp(gs)*g2; b2=4*rho**2*qm*S*math.exp(4*rho*S)
            c=(d<=e*(1+1e-6)+1e-13) and e<=eg*(1+1e-9)+1e-13 and eg<=b1*(1+1e-9) and b1<=b2*(1+1e-9); ok&=c
            print(f'{n} {name:6s} {rho:4.2f} | {e:.6g} | {d:.6g} | {eg:.6g} | {b1:.6g} | {b2:.6g} | {c}')
        x=4*S
        for s in (4,6,8):
            cnt=sum(v for (l,L),v in D.items() if L<=s); b=(s*s/x)*qm*(math.e*x/s)**s; bn=qm*(math.e*x/s)**s
            ok&=cnt<=min(b,bn)
            print(f'    relations of length<={s}: exact {cnt:.4g}; bound of the text {bn:.4g}; bound of the second derivation {b:.4g}')
print('all inequalities hold:',ok)
