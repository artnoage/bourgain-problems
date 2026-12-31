import sys; sys.path.insert(0,'.')
import numpy as np
from mnum import *
from scipy.special import beta
r2=np.sqrt(2); K3=np.array([[-1,1+1j,1j/r2],[1-1j,-1,1j/(2*r2)],[-1j/r2,-1j/(2*r2),0]])
C,F=coinK(K3)
txt=np.array([[225+189j,489+27j,78-702j,274+486j],[-447-77j,393-11j,442+286j,678-198j],[2*(297-49j),2*(347-7j),2*(39+182j),2*(-150-126j)],[2*(347-7j),2*(-255-1j),2*(234+26j),2*(207-18j)]])/1066
print('C of the text vs K: %.1e'%abs(C-txt).max(),' unitary %.1e'%abs(txt@txt.conj().T-np.eye(4)).max())
ex=[-1,0,1,3,5,6,7,9,11,12,13,15,17,18]
S=[];Y=[]
for rho in np.geomspace(1e-5,1e-2,14):
    for ph in np.linspace(0.12,np.pi-0.12,7):
        s=rho*np.exp(1j*ph); S.append(s); Y.append(Mnum(C,s,tol=1e-14,brk=[0.0,2*np.arctan2(1,-2/3)]).ravel())
S=np.array(S); Y=np.array(Y); A=np.stack([S**(e/6) for e in ex],1); W=1/abs(S)**(-1/6); sc=abs(A*W[:,None]).max(0)
sol,_,rk,sv=np.linalg.lstsq(A*W[:,None]/sc,Y*W[:,None],rcond=1e-15); sol=sol/sc[:,None]; print('residual %.1e'%abs(A@sol-Y).max(),'cond %.1e'%(sv[0]/sv[-1]))
co={e:sol[i].reshape(4,4) for i,e in enumerate(ex)}
# certificate values
from cert_a import *
c=FoldCoin(1,G(0,2),G(0,1),Fr(0),e=-1); Kc=c.Kreg(); U=data(c); f=lambda M: np.array([[complex(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())])
Kn=f(Kc); print('K fit - K certificate: %.2e'%abs(co[0]-Kn).max(), ' |K| %.2f'%abs(Kn).max())
u={k:f(v).ravel() for k,v in U.items()}; o=lambda x,y: np.outer(x,y.conj())
def Inb(n,b): return ((-1)**n+np.exp(-1j*np.pi*(n+1)/3))/3*B(( n+1)/3,-b-(n+1)/3)
from scipy.special import gamma
def B(a,c): return gamma(a)*gamma(c)/gamma(a+c)
phi=lambda m,l: Inb(m,l-.5)
u0,u1,u2,w1=u[(0,0)],u[(1,0)],u[(2,0)],u[(0,1)]
P={-1:np.pi*phi(0,0)*o(u0,u0),1:np.pi*phi(1,0)*(o(u0,u1)+o(u1,u0)),3:np.pi*phi(2,0)*(o(u0,u2)+o(u2,u0)+o(u1,u1))}
print('phi00',phi(0,0),'phi10',phi(1,0),'phi20 (=0 at theta=0?)',phi(2,0),'phi30',phi(3,0),'phi01',phi(0,1))
for e in (-1,1,3): print('coefficient of s^(%d/6): fit-prediction %.2e, size %.3f'%(e,abs(co[e]-P[e]).max(),abs(co[e]).max()))
Q=np.eye(4)-o(u0,u0)/np.vdot(u0,u0).real
P5=np.pi*(phi(3,0)*(o(u1,u2)+o(u2,u1))+phi(0,1)*o(w1,w1)); print('coefficient of s^(5/6) compressed to u0-perp: diff %.2e, size %.3f'%(abs(Q@(co[5]-P5)@Q).max(),abs(Q@co[5]@Q).max()))
