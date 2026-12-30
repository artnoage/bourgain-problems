"""Test only: the constants S_ij of Section 4.5 of the note by another method (floating point). The J_j are continued around the circle |sigma| = r
by their linear differential equation (Picard-Fuchs), and the six-fold contour integrals of conj(g_i) g_j are computed; output: the mean of S_ij(eps)/eps^3 for eps = e and eps = -e
(this removes the error of order eps), i, j = 0, 1, 2, 3, r, and the values of the text.   usage: python3 a2ode.py e radius"""
import numpy as np, sys
from scipy.integrate import solve_ivp
GX,GW=np.polynomial.legendre.leggauss(160)
def JJ(s,u,v):
    """J_0, J_1, J_2 for real s, u, v: P = s-y^4+u y^2+v y, P^(-1/2) = -i |P|^(-1/2) where P < 0; finite parts at infinity"""
    r=np.roots([-1,0,u,v,s]); re=np.sort(r[abs(r.imag)<1e-9*(1+abs(r))].real); out=np.zeros(3,complex); P=lambda y: s-y**4+u*y*y+v*y
    def ends(y,w):      # P < 0; P^(-1/2)+i/(1+y^2) without cancellation
        q=np.sqrt(-P(y)); d=-1j*((2+u)*y*y+v*y+1+s)/(q*(1+y*y)*(1+y*y+q)); out[0]+=np.sum(w*(-1j)/q); out[1]+=np.sum(w*y*d); out[2]+=np.sum(w*y*y*d)
    if len(re)==0:
        th=GX*np.pi/2; ends(np.tan(th),GW*np.pi/2/np.cos(th)**2); out[2]+=1j*np.pi; return out      # finite part of int -i y^2/(1+y^2) = i pi
    for a,b in zip(re[:-1],re[1:]):
        th=GX*np.pi/2; y=(a+b)/2+(b-a)/2*np.sin(th); p=P(y); f=np.where(p>0,1,-1j)/np.sqrt(abs(p)); w=GW*np.pi/2*(b-a)/2*np.cos(th)
        for j in range(3): out[j]+=np.sum(w*f*y**j)
    for sg,e in ((1,re[-1]),(-1,re[0])):
        x=(GX+1)/2; L=1+abs(e); ends(e+sg*L*(x/(1-x))**2,GW/2*L*2*x/(1-x)**3)
        out[1]+=.5j*sg*np.log(1+e*e); out[2]+=1j*(sg*e+np.pi/2-sg*np.arctan(e))
    return out
u=6.
def matrix(eps,r):
    v=-8+eps
    def dJ(s,J):
        J0,J1,J2=J; A=-(u*v/4)/(1.5*v); B=-(2*s+u*u/2)/(1.5*v)
        m=np.array([[2*s+u*A,1.5*v+u*B],[u*s-3*v*v/8-2*s*A,-u*v/4-2*s*B]]); K0,K1=np.linalg.solve(m,[J0,J2])
        return -.5*np.array([K0,K1,A*K0+B*K1])
    def G(s,J):
        J0,J1,J2=J; J3=u/2*J1+v/4*J0
        return np.array([1/J0,J1/J0,J2-J1*J1/J0,J3-J1*J2/J0,J2/J0])
    def side(sg):
        s0=3-eps+sg*r; j=np.array(JJ(s0,u,v),complex); y0=np.concatenate([j,j.conj(),np.zeros(25)]).astype(complex)
        def f(th,y):
            z=sg*r*np.exp(1j*th); s=3-eps+z; dz=1j*z
            return np.concatenate([dJ(s,y[:3])*dz,dJ(s,y[3:6])*dz,(np.outer(G(s,y[3:6]),G(s,y[:3]))*dz*sg).ravel()])
        sol=solve_ivp(f,(0,12*np.pi),y0,method='DOP853',rtol=1e-12,atol=1e-14)
        assert abs(sol.y[:3,-1]-j).max()<1e-10          # the J_j return after six turns
        return sol.y[6:,-1].reshape(5,5)/(12j*np.pi)
    return (side(1)+side(-1))/eps**3
e,r=float(sys.argv[1]),float(sys.argv[2]); Y=(matrix(e,r)+matrix(-e,r))/2
np.set_printoptions(precision=8,linewidth=160,suppress=True)
print(Y.real); print('largest imaginary part %.1e'%abs(Y.imag).max())
p,k=9.90673011043018559e-5,-3.7603513596622867
T={(0,2):p,(1,2):-np.pi*p,(2,2):7.1387254383912167e-3,(0,3):k*p,(1,3):-np.pi*k*p,(2,3):2.1865173771302536e-2,(3,3):3.6376942321429365e-2}
print('largest relative deviation from the values of the text: %.1e; largest of the entries that are 0 by (4.5): %.1e'%(max(abs(Y[i].real/x-1) for i,x in T.items()),max(abs(Y[i]) for i in [(0,0),(0,1),(1,1),(0,4),(1,4),(2,4),(3,4),(4,4)])))
