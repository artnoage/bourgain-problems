# numerical check of (4.1),(4.2),(4.3),(4.5),(2.3),(2.4) and Lemma 4.2 forms at random data
import numpy as np
rng=np.random.default_rng(5)
def frame(a,b):
    n=np.hypot(a,b); ah,bh=a/n,b/n; s=np.sqrt(2)
    return ah,bh,np.array([a,a,b,b])+0j,np.array([[1,0,bh],[-1,0,bh],[0,1,-ah],[0,-1,-ah]])/s
def coin(K,a,b):
    ah,bh,u,f=frame(a,b); I=np.eye(3); return f@((K-1j*I)@np.linalg.inv(K+1j*I))@f.T+np.outer(u,u.conj())/np.vdot(u,u).real
def herm(): A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); return (A+A.conj().T)/2
D=lambda k1,k2: np.diag(np.exp(1j*np.array([k1,-k1,k2,-k2])))
a,b=.7,1.3; ah,bh,u,f=frame(a,b); K=herm(); C=coin(K,a,b); k1,k2=.9,-1.7; X,v=1/np.tan(k1/2),1/np.tan(k2/2); KT=np.diag([X,-X,v,-v]); r=np.array([bh*X,-ah*v])
S=np.array([[0,0,r[0]],[0,0,r[1]],[r[0],r[1],0]]); Kr=K-S; I4=np.eye(4)
print('(4.1)',np.linalg.det(I4-D(k1,k2)@C)-16*np.sin(k1/2)**2*np.sin(k2/2)**2*np.linalg.det(Kr)/np.linalg.det(K+1j*np.eye(3)))
print('(4.2)',abs(np.linalg.inv(I4-D(k1,k2)@C)-.5j*((KT-1j*I4)+(KT+1j*I4)@f@np.linalg.inv(Kr)@f.T@(KT-1j*I4))).max())
Kp=K[:2,:2]; ad=np.array([[Kp[1,1],-Kp[0,1]],[-Kp[1,0],Kp[0,0]]]); kk=K[:2,2]-r; print('(4.3)',np.linalg.det(Kr)-(K[2,2]*np.linalg.det(Kp)-kk.conj()@ad@kk))
def band(C,k):
    w=np.linalg.eigvals(D(*k)@C); E=-np.angle(w); return E[np.argmin(abs(E))]
h=1e-3; H=np.array([[ (band(C,(h,0))+band(C,(-h,0)))/h**2, (band(C,(h,h))-band(C,(h,-h))-band(C,(-h,h))+band(C,(-h,-h)))/(4*h*h)],[0,(band(C,(0,h))+band(C,(0,-h)))/h**2]])
print('(2.3)',H[0,0]+ah**2*K[0,0].real,H[0,1]+ah*bh*K[0,1].real,H[1,1]+bh**2*K[1,1].real)
# fold: Re K' e~=0
e=np.array([1.,.6]); et=np.array([ah*e[0],bh*e[1]]); g=np.array([-et[1],et[0]]); K2=herm(); y=.8; K2[:2,:2]=-np.outer(g,g)+1j*y*np.array([[0,1],[-1,0]]); C2=coin(K2,a,b); h=2e-2
E=lambda t: band(C2,(t*e[0],t*e[1])); q3=(8*(E(h)-E(-h))-(E(2*h)-E(-2*h)))/(2*(8-8)*h**3) if False else None
c=np.polyfit(np.linspace(-.1,.1,21),[E(t) for t in np.linspace(-.1,.1,21)],8)[::-1]; print('(2.4)',c[1:4],-.5*e[0]*e[1]*y*np.imag(ah*e[0]*K2[2,0]+bh*e[1]*K2[2,1]))
# (C0)
K3=herm(); K3[1,1]=0; C3=coin(K3,a,b); m=(np.array([[0,-K3[0,1]],[-K3[1,0],K3[0,0]]])@K3[:2,2]).real; v0=m[0]/(ah*K3[0,1].real)
uv=lambda v: f[:,1]-1j*(K3[0,1]*f[:,0]+K3[2,1]*f[:,2])-1j/(np.sqrt(2)*b)*(v+ah*K3[2,1])*u
for v in (.3,v0): k2=2*np.arctan2(1,v); w=uv(v); print('(4.5) residual %.1e'%abs(D(0,k2)@C3@w-w).max(),'balance',abs(w[0])**2-abs(w[1])**2,abs(w[2])**2-abs(w[3])**2)
