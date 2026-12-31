# Second derivation B: b(w,p) = -(1/pi) int_0^pi G(sqrt(h) cos phi) dphi, G = N_2/(2 pi sqrt(V)), D(y) = V*((t-m)^2-h).
# Test against M itself: M(e^{i(th_c+w)}) must equal a(w)+b(w) Log(-iw) with a holomorphic at w=0.
# b(w) is computed from the residue formula alone; then a:=M-b Log(-iw) is tested for holomorphy: its values on two half circles
# |w|=rho1, Im w>0 and on the real axis are fitted by one polynomial.
import numpy as np
from coins import *
import mz
rng=np.random.default_rng(7)
def data(C,z,y):
    """A,B,G,P0,P1,P2 at one point y"""
    y=np.array([y]); xs=np.array([1,np.exp(2j*np.pi/3),np.exp(-2j*np.pi/3)]); Pv=[];qv=[]
    for x in xs:
        d=np.array([1/(x*y[0]),x,y[0]]); X=np.eye(3)-z*np.diag(d)@C; Ad=mz.adj3(X[None])[0]
        Pv.append(x*Ad); qv.append(x*np.linalg.det(X))
    F=np.conj(np.array([[x**k for x in xs] for k in range(3)]))/3
    P=np.tensordot(F,np.array(Pv),axes=(1,0)); q=F@np.array(qv); return q[2],q[1],q[0],P
def Dq(C,z,t,kc):
    A,B,G,P=data(C,z,np.exp(1j*(kc+t))); return B*B-4*A*G
def bB(C,thc,kc,w,n=24):
    """b(w) from the pinch formula; zeros t1,t2 of D near 0 found by Newton; V=D/((t-t1)(t-t2)); sqrt(V) by continuity from the known sign rule"""
    z=np.exp(1j*(thc+w))
    # zeros via local quadratic model + Muller/Newton
    f=lambda t:Dq(C,z,t,kc)
    e=1e-3; f0=Dq(C,np.exp(1j*thc),0,kc)
    D2=(Dq(C,np.exp(1j*thc),e,kc)+Dq(C,np.exp(1j*thc),-e,kc)-2*f0)/e**2/2
    g=np.sqrt(-f(0)/D2+0j); r=[g,-g]
    for _ in range(60):
        n1=[]
        for i in range(2):
            v=f(r[i])/(D2*(r[i]-r[1-i])); n1.append(r[i]-v)
        ch=max(abs(n1[0]-r[0]),abs(n1[1]-r[1])); r=n1
        if ch<1e-15: break
    m=(r[0]+r[1])/2; sh=(r[0]-r[1])/2
    tot=0
    for l in range(n):
        ph=np.pi*(l+.5)/n; Y=sh*np.cos(ph); t=m+Y
        A,B,G,P=data(C,z,np.exp(1j*(kc+t))); N2=P[1]-B*P[0]/(2*G)-B*P[2]/(2*A)
        V=(B*B-4*A*G)/((t-r[0])*(t-r[1])); sq=np.sqrt(V); ref=np.sqrt(D2+0j)
        if (sq/ref).real<0: sq=-sq
        tot=tot+N2/(2*np.pi*sq)
    return -tot/n
worst0=0; res=[]; cnt=0
import sys
for it in range(int(sys.argv[1]) if len(sys.argv)>1 else 12):
    C=haar(rng); L=critical_zeros(C,3000); L=[c for c in L if abs(c['eps2'])>.02]
    if not L: continue
    L=sorted(L,key=lambda c:c['theta']); ths=np.array([c['theta'] for c in L])
    c=L[rng.integers(len(L))]; thc=c['theta']; k=c['k']
    oth=np.abs((ths-thc+np.pi)%TP-np.pi); gap=np.sort(oth)[1]
    if gap<.1: continue
    d=inv_data(C)
    if abs(d['r'][0]-d['r'][1])<.05: continue
    # b(0): compare modulus with projection/(2 pi sqrt|det Hess|)
    X=np.diag(np.exp(1j*k))@C; mu,U=np.linalg.eig(X); i0=np.argmin(abs(mu*np.exp(1j*thc)-1)); u=U[:,i0]; Pi=np.outer(u,u.conj())
    def th(k1,k2):
        m=np.linalg.eigvals(np.diag(np.exp(1j*np.array([-(k1+k2),k1,k2])))@C); j=np.argmin(abs(m*np.exp(1j*thc)-1)); return -np.angle(m[j]*np.exp(1j*thc))
    h=1e-3; K=k; f=lambda a,b:th(K[1]+a,K[2]+b)
    H11=(-f(2*h,0)+16*f(h,0)-30*f(0,0)+16*f(-h,0)-f(-2*h,0))/(12*h*h); H22=(-f(0,2*h)+16*f(0,h)-30*f(0,0)+16*f(0,-h)-f(0,-2*h))/(12*h*h)
    H12=(f(h,h)-f(h,-h)-f(-h,h)+f(-h,-h))/(4*h*h); dH=H11*H22-H12**2
    dHfd=dH; dH=4*c['eps2']/(9*(np.cos(c['Theta'])-c['lam'])**2)
    b0=(bB(C,thc,k[2],1e-6*(1+.3j))*2-bB(C,thc,k[2],2e-6*(1+.3j))); tb=np.trace(b0)
    e0=np.max(abs(b0-tb*Pi)); e1=abs(abs(tb)*2*np.pi*np.sqrt(abs(dH))-1); 
    kind='saddle' if dH<0 else ('max' if H11<0 else 'min')
    # sign and phase: author: b(0)=-(det iota) Pi/(2 pi sqrt|det H|), det iota = 1 (saddle), -i (min: eps=+,+), +i (max)
    di={'saddle':1,'min':-1j,'max':1j}[kind]; sgn=tb/(-di/(2*np.pi*np.sqrt(abs(dH)))); s=1 if sgn.real>0 else -1
    # holomorphy of a = M - b Log(-iw): polynomial fit on a grid in the upper half disc
    rs=[]
    for rad in (min(.02,gap/6),min(.02,gap/6)/3,min(.02,gap/6)/9):
        ws=[rad*q*np.exp(1j*f_) for q in (.3,.6,1) for f_ in np.pi*(np.arange(7)+.5)/7]
        Mv=np.array([mz.M(np.exp(1j*(thc+w)),C) for w in ws]).reshape(len(ws),9)
        a=Mv-np.array([s*bB(C,thc,k[2],w)*np.log(-1j*w) for w in ws]).reshape(len(ws),9)
        Vd=np.array([[(w/rad)**j for j in range(7)] for w in ws]); co,*_=np.linalg.lstsq(Vd,a,rcond=None); r1=np.max(abs(Vd@co-a))
        co,*_=np.linalg.lstsq(Vd,Mv,rcond=None); r2=np.max(abs(Vd@co-Mv)); rs.append(r1)
    cnt+=1; print("%-6s modulus error %.1e phase factor %+.8f%+.1ei Hessian exact/finite diff -1 = %.0e | residual of a at radius R,R/3,R/9: %.1e %.1e %.1e ; M alone %.1e"%(kind,e1,sgn.real,sgn.imag,dH/dHfd-1,*rs,r2),flush=True)
print("cases",cnt)
