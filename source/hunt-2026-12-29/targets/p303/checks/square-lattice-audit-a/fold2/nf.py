"""normal form of Section 3.1: coin from (a,T)"""
import mpmath as mp
def basis(a):
    a=mp.mpf(a); b=mp.sqrt(1-a*a); r=mp.sqrt(2)
    phi=mp.matrix([a,a,b,b])/r; e1=mp.matrix([1,-1,0,0])/r; e2=mp.matrix([0,0,1,-1])/r; e0=mp.matrix([b,b,-a,-a])/r
    return phi,e1,e2,e0,b
def coin(a,T):
    """T 3x3 hermitian mp.matrix in the basis e1,e2,e0"""
    phi,e1,e2,e0,b=basis(a); V=(T+1j*mp.eye(3))*mp.inverse(T-1j*mp.eye(3))
    E=mp.zeros(4,3)
    for i in range(4): E[i,0]=e1[i]; E[i,1]=e2[i]; E[i,2]=e0[i]
    return phi*phi.H+E*V*E.H
def Dk(k1,k2): return mp.diag([mp.expj(k1),mp.expj(-k1),mp.expj(k2),mp.expj(-k2)])
def Tmat(T11,t,tau,T22,x,y,T00):
    T=mp.matrix(3,3); T[0,0]=T11; T[1,1]=T22; T[0,1]=mp.mpc(t,tau); T[1,0]=mp.mpc(t,-tau); T[2,2]=T00
    for j in (0,1): T[j,2]=mp.mpc(x[j],y[j]); T[2,j]=mp.mpc(x[j],-y[j])
    return T
def p(C,k1,k2,z): return mp.det(mp.eye(4)-z*Dk(k1,k2)*C)
