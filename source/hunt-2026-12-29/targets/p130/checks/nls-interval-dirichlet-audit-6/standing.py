#!/usr/bin/env python3
"""Second check of Section 11: frequencies at the periodic solution with only mode 1 excited, f(y)=b y, b=+-1.
Standing wave u=e^{-i mu t} phi, phi=sqrt2 sum p_j sin jx (Newton), I_1 := sum p_j^2 (the normal form preserves the mass).
Linearization in the rotating frame: Omega w = (L-mu+2 b phi^2) w + b phi^2 wbar;  omega_j = mu + Omega_j."""
import numpy as np
K=48; n=8*K; x=np.pi*(np.arange(n)+.5)/n                       # midpoint rule on (0,pi): exact for the trigonometric polynomials which occur
j=np.arange(1,K+1); Phi=np.sqrt(2)*np.sin(np.outer(x,j))       # columns: basis functions; mean over (0,pi) of products
def standing(I1,b):
    p=np.zeros(K); p[0]=np.sqrt(I1); mu=1+1.5*b*I1
    for it in range(50):
        u=Phi@p; F=np.concatenate([j**2*p+b*(Phi.T@(u**3))/n-mu*p,[p@p-I1]])
        J=np.zeros((K+1,K+1)); J[:K,:K]=np.diag(j**2-mu)+3*b*(Phi.T*(u**2))@Phi/n; J[:K,K]=-p; J[K,:K]=2*p
        d=np.linalg.solve(J,-F); p=p+d[:K]; mu+=d[K]
        if np.abs(d).max()<1e-15: break
    return p,mu
def freqs(I1,b):
    p,mu=standing(I1,b); u=Phi@p
    V=b*(Phi.T*(u**2))@Phi/n
    A=np.diag(j**2-mu)+2*V
    # (A-V)(A+V) f = Omega^2 f
    ev=np.linalg.eigvals((A-V)@(A+V)); ev=np.sort(ev.real)
    Om=np.sqrt(np.maximum(ev,0))                               # Omega_1=0, then Omega_j>0 (j^2-mu>0)
    return mu,mu+Om
G=lambda l,jj:1/(jj-l)**2+1/(jj+l)**2
quads=[(2,11,5,10),(2,9,6,7),(3,11,7,9),(4,7,1,8),(4,13,8,11),(3,14,6,13),(5,14,10,11),(6,13,3,14),(2,14,10,10),(2,16,8,14),(5,10,2,11),(7,14,7,14)]
quads=[q for q in quads if q[0]**2+q[1]**2==q[2]**2+q[3]**2 and 1 not in q and sorted(q[:2])!=sorted(q[2:])]
if __name__=='__main__':
    for I1 in (0.01,0.001):
        for b in (1.0,-1.0):
            mu,w=freqs(I1,b)
            print('I1=%g b=%+g mu=%.10f'%(I1,b,mu))
            # single frequencies against omega_j = j^2 + 2 b I1 - (b^2/8) I1^2 G_1(j)
            r=[(w[k-1]-k*k-2*b*I1)/I1**2 for k in range(2,17)]
            print('   (omega_j-j^2-2bI1)/I1^2, j=2..16 :',' '.join('%.4f'%v for v in r))
            print('   -G_1(j)/8                        :',' '.join('%.4f'%(-G(1,k)/8) for k in range(2,17)))
            for q in quads:
                D=(w[q[0]-1]+w[q[1]-1]-w[q[2]-1]-w[q[3]-1])/I1**2
                th=-(G(1,q[0])+G(1,q[1])-G(1,q[2])-G(1,q[3]))/8
                print('   ',q,'D/I1^2 = %.4f   theory %.4f'%(D,th))
