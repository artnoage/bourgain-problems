"""Independent test of the meridian lemma on a 2x2 model:
 M = a + i[ phi phi^* J_0 + (psi phi^*+phi psi^*) J_1 + psi psi^* (delta/3) J_0 ]   (= a + i int Phi(y)Phi(y)^* P^{-1/2} dy, Phi=phi+y psi)
 I(delta) = int_{-r}^{r} N^*N dsigma for real delta>0, 45 digits, NO contour deformation. Claim: I = A(delta^{1/4}) - (3/2) log(delta) Y(delta)."""
import mpmath as mp, sys, pickle
from multiprocessing import Pool
from cusp import Cusp, jser, coeff
mp.mp.dps=85
a=mp.matrix([[mp.mpc('1.3','0.2'),mp.mpc('0.4','0.2')],[mp.mpc('-0.1','0.5'),mp.mpc('0.9','0.3')]])
w=mp.matrix([mp.mpc('0.3','-0.2'),mp.mpc('0.8','0.35')])      # psi (with a phi-component)
phi=mp.matrix([1,0]); PP=phi*phi.H; PW=w*phi.H+phi*w.H; WW=w*w.H
r=mp.mpf(1)/4; Lam=mp.mpf(2); sc=2/mp.mpf(3)**mp.mpf('1.5')
def NN(J0,J1,de):
    N=mp.inverse(a+1j*(PP*J0+PW*J1+WW*(de/3*J0))); return N.H*N
def flat(X): return [X[i,j] for i in range(2) for j in range(2)]
def inner_nodes(h=mp.mpf(1)/110):
    """nodes s>0 for int over [0,sc] and [sc,Lam] with J_j(s,1), tanh-sinh"""
    C=Cusp(); out=[]
    for L,sg in ((sc,-1),(Lam-sc,1)):      # s = sc + sg*L*q, q in (0,1)
        k=-620
        while k<=620:
            t=k*h; e=mp.pi*mp.sinh(t); q=1/(1+mp.exp(e)); wt=L*h*mp.pi*mp.cosh(t)*q*(1/(1+mp.exp(-e)))
            if wt>mp.mpf(10)**(-80):
                s=sc+sg*L*q
                if sg<0: s=sc-L*q if q<0.5 else L*(1/(1+mp.exp(-e)))
                # u=(sc/s)^2, d=1-u=(s-sc)(s+sc)/s^2
                u=(sc/s)**2; d=sg*L*q*(s+sc)/s**2; x=s**(-mp.mpf(2)/3)
                out.append((s,wt,s**(-mp.mpf(1)/6)*C.j0(x,u,d),s**(mp.mpf(1)/6)*C.j1(x,u,d)))
            k+=1
    return out
import numpy as np
def gl(n):
    x,wg=[],[]
    xs,_=np.polynomial.legendre.leggauss(n)
    for x0 in xs:
        z=mp.mpf(float(x0))
        for _ in range(8):
            p0,p1=mp.mpf(1),z
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*z*p1-(k-1)*p0)/k
            dp=n*(z*p1-p0)/(z*z-1); z-=p1/dp
        x.append(z); wg.append(2/((1-z*z)*dp*dp))
    return x,wg
def I(args):
    eps,IN,G=args; de=eps**4; tot=[mp.mpc(0)]*4
    for s,wt,j0,j1 in IN:
        for sg in (1,-1):
            J0=j0/eps; J1=j1*eps
            if sg<0: J0,J1=-1j*mp.conj(J0),1j*mp.conj(J1)
            f=flat(NN(J0,J1,de)); tot=[t+wt*eps**6*v for t,v in zip(tot,f)]
    # outer: sigma=vs^6, vs from Lam^{1/6} eps to r^{1/6}; log-subdivision
    lo=mp.log(Lam**(mp.mpf(1)/6)*eps); hi=mp.log(r**(mp.mpf(1)/6)); n=int(mp.ceil((hi-lo)/mp.mpf('0.35')))
    for m in range(n):
        A,B=lo+(hi-lo)*m/n,lo+(hi-lo)*(m+1)/n
        for xg,wg in zip(*G):
            l=(A+B)/2+(B-A)/2*xg; vs=mp.exp(l); x=(eps/vs)**4; j0=jser_c(0,x)/vs; j1=jser_c(1,x)*vs; wt=wg*(B-A)/2*6*vs**6
            for sg in (1,-1):
                J0,J1=j0,j1
                if sg<0: J0,J1=-1j*mp.conj(J0),1j*mp.conj(J1)
                f=flat(NN(J0,J1,de)); tot=[t+wt*v for t,v in zip(tot,f)]
    return tot
CF={}
def jser_c(j,x):
    s=mp.mpf(0); m=1
    for k in range(400):
        if (j,k) not in CF: CF[j,k]=coeff(j,k)
        t=CF[j,k]*x**k; s+=t; m=max(m*(k%3!=0),abs(t))
        if k%3==2 and k>5 and m<mp.eps*abs(s)*1e-3: break
    return s
if __name__=="__main__":
    IN=inner_nodes(); G=gl(64); print("inner nodes",len(IN))
    K=int(sys.argv[1]); emax=mp.mpf(sys.argv[2]); emin=emax/8; n=K
    E=[(emin+emax)/2+(emax-emin)/2*mp.cos(mp.pi*(2*i+1)/(2*n)) for i in range(n)]
    with Pool(8) as P: V=P.map(I,[(e,IN,G) for e in E],chunksize=1)
    pickle.dump((K,E,V),open('model43b.pkl','wb')); print("done")
