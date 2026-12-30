# (A) reduction: integrate i v' = dK/d(conj v) (finite truncation, with a few k's) and compare with the reduced Hamiltonian system (3.4)
# (B) normal form: K(Phi(v)) - E(v) - Q(v) = O(|v|^6)
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1)
# ---------- (A)
nm=12   # modes 0..11, chain index i = n-7, i=0..4
ks=[np.array([-1,3,-3,1,0]),np.array([0,-1,3,-3,1])]   # R'_0, R'_1
def dK(v,lam):
    n=np.arange(nm)
    L=np.sum(abs(v)**2)
    A=v[0]*v[4]*v[5]; B=v[1]*v[2]*v[6]; S=abs(A-B)**2
    Y=0; dY=np.zeros(nm,complex)
    for k in ks:
        mon=1+0j
        for i,ki in enumerate(k):
            mon*= v[7+i]**(2*ki) if ki>0 else np.conj(v[7+i])**(-2*ki)
        Y+=2*mon.real
        for i,ki in enumerate(k):
            if ki==0: continue
            # d/dconj v of mon (contains conj v if ki<0) and of conj(mon) (contains conj v if ki>0)
            if ki<0: dY[7+i]+= (-2*ki)*mon/np.conj(v[7+i])
            else: dY[7+i]+= (2*ki)*np.conj(mon)/np.conj(v[7+i])
    dS=np.zeros(nm,complex)
    # S=(A-B)(conj A-conj B); d/dconj v
    for j,(a,b) in {0:(4,5),4:(0,5),5:(0,4)}.items(): dS[j]=(A-B)*np.conj(v[a]*v[b])
    for j,(a,b) in {1:(2,6),2:(1,6),6:(1,2)}.items(): dS[j]=-(A-B)*np.conj(v[a]*v[b])
    d=n**2*v+2*lam*L*v-lam*abs(v)**2*v
    d+=lam*dS*(1-abs(v[3])**2*Y)-lam*S*abs(v[3])**2*dY
    d[3]-=lam*S*v[3]*Y
    return d
def redrhs(J,th,p,q,eps,mu):
    # H=|J|^2/2+3p^2-(eps^2+mu V)S ; V=-2 sum eps^{2|k|_1} prod J^{|k|} cos(2k.th)
    S=2+6*p*p-2*(1-p*p)**1.5*np.cos(q); Sp=12*p+6*p*np.sqrt(1-p*p)*np.cos(q); Sq=2*(1-p*p)**1.5*np.sin(q)
    V=0;VJ=np.zeros(5);Vt=np.zeros(5)
    for k in ks:
        n1=np.sum(abs(k)); rho=eps**(2*n1)*np.prod(J**abs(k)); ph=2*k@th
        V-=2*rho*np.cos(ph); VJ-=2*rho*np.cos(ph)*abs(k)/J; Vt+=2*rho*np.sin(ph)*2*k
    return mu*S*Vt, J-mu*VJ*S, (eps**2+mu*V)*Sq, 6*p-(eps**2+mu*V)*Sp   # J', th', p', q'
for lam in (1.3,-0.7):
    eps=0.8; J3=0.9; mu=eps**4*J3; sg=np.sign(lam)
    J=np.array([1.2,0.9,1.1,0.8,1.05]); th=rng.uniform(0,6,5); p=0.1;
    the=rng.uniform(0,6,7); q=the[0]+the[4]+the[5]-the[1]-the[2]-the[6]
    Je=np.array([1+p,1-p,1-p,J3,1+p,1+p,1-p])
    v0=eps*np.concatenate([np.sqrt(Je)*np.exp(1j*sg*the),np.sqrt(J)*np.exp(1j*sg*th)])
    T=3.0
    f=lambda t,u:(lambda d:np.concatenate([(-1j*d).real,(-1j*d).imag]))(dK(u[:nm]+1j*u[nm:],lam))
    s=solve_ivp(f,[0,T],np.concatenate([v0.real,v0.imag]),rtol=1e-11,atol=1e-13,method='DOP853')
    vT=s.y[:nm,-1]+1j*s.y[nm:,-1]
    def g(t,u):
        a=redrhs(u[:5],u[5:10],u[10],u[11],eps,mu); return np.concatenate([a[0],a[1],[a[2]],[a[3]]])
    s2=solve_ivp(g,[0,abs(lam)*eps**2*T],np.concatenate([J,th,[p],[q]]),rtol=1e-12,atol=1e-14,method='DOP853')
    print("lam",lam,"actions full  :",abs(vT[7:])**2/eps**2,(abs(vT[0])**2/eps**2-1,1-abs(vT[1])**2/eps**2))
    print("      actions reduced:",s2.y[:5,-1],s2.y[10,-1], " initial:",J,p, "J3 const:",abs(vT[3])**2/eps**2)
