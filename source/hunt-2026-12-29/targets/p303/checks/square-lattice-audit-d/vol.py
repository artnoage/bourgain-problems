import numpy as np, sys
from walk import *
def cub(g2,g3):
    """roots of 4x^3-g2 x-g3, vectorised"""
    p=-g2/4; q=-g3/4; d=np.sqrt(q*q/4+p**3/27+0j); u3=-q/2+d; alt=-q/2-d; u3=np.where(abs(alt)>abs(u3),alt,u3)
    u=u3**(1/3); om=np.exp(2j*np.pi/3); r=[]
    for k in range(3):
        uu=u*om**k; r.append(uu-p/(3*uu))
    return np.array(r)
def cagmv(a,b):
    for _ in range(12):
        a1=(a+b)/2; b1=np.sqrt(a*b+0j); b1=np.where(abs(a1-b1)>abs(a1+b1),-b1,b1); a,b=a1,b1
    return a
def areav(g2,g3):
    e1,e2,e3=cub(g2,g3); s=np.sqrt(e1-e3)
    w1=np.pi/cagmv(s,np.sqrt(e1-e2)); w2=1j*np.pi/cagmv(s,np.sqrt(e2-e3))
    return abs((np.conj(w1)*w2).imag)
_r,_wr=np.polynomial.legendre.leggauss(48); _r=(_r+1)/2; _wr=_wr/2; _nt=96
_t=2*np.pi*(np.arange(_nt)+.5)/_nt; _w=(_r[:,None]*np.exp(1j*_t)[None,:]).ravel(); _W=np.repeat(_r*_wr,_nt)*2*np.pi/_nt
def V(q):
    I,J=IJ(quartic(q,_w)); return 4*(areav(I/12,J/432)*_W).sum()
if __name__=='__main__':
    import pickle, time
    Q=pickle.load(open('q4coins.pkl','rb')); from t4 import lattice_values,triples
    t0=time.time()
    for s,C,T,L in Q[:8]:
        T=triples(lattice_values(C)); t=2*T[0][3]+T[0][0]+2*T[0][1]+T[0][2]
        Vf=t**2/2-sum((a+2*b+c)**2/4+(a*a+c*c)/2 for a,b,c,z in T); print(Vf,V(qarr(C)))
    print(time.time()-t0)
