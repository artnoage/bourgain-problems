#!/usr/bin/env python3
"""As standing.py, with f(y)=b y+f2 y^2: divisor of (3,11,7,9) at the exact standing wave of the mode 1 with I_1=0.1."""
import numpy as np
K=48; n=16*K; x=np.pi*(np.arange(n)+.5)/n; j=np.arange(1,K+1); Phi=np.sqrt(2)*np.sin(np.outer(x,j))
def solve(I1,b,f2,want_p=False):
    p=np.zeros(K); p[0]=np.sqrt(I1); mu=1+1.5*b*I1
    for it in range(60):
        u=Phi@p; g=(b*u**2+f2*u**4)*u; dg=3*b*u**2+5*f2*u**4
        F=np.concatenate([j**2*p+(Phi.T@g)/n-mu*p,[p@p-I1]])
        J=np.zeros((K+1,K+1)); J[:K,:K]=np.diag(j**2-mu)+(Phi.T*dg)@Phi/n; J[:K,K]=-p; J[K,:K]=2*p
        d=np.linalg.solve(J,-F); p+=d[:K]; mu+=d[K]
        if abs(d).max()<1e-15: break
    u=Phi@p; Lp=np.diag(j**2-mu)+(Phi.T*(3*b*u**2+5*f2*u**4))@Phi/n; Lm=np.diag(j**2-mu)+(Phi.T*(b*u**2+f2*u**4))@Phi/n
    ev=np.sort(np.linalg.eigvals(Lm@Lp).real)
    if want_p: return mu+np.sqrt(np.maximum(ev,0)),p
    return mu+np.sqrt(np.maximum(ev,0))
for f2 in (0.0,0.1,1.0) if __name__=='__main__' else ():
    for b in (-1.0,1.0):
        for I1 in (0.1,0.03,0.01):
            w=solve(I1,b,f2); D=lambda q:w[q[0]-1]+w[q[1]-1]-w[q[2]-1]-w[q[3]-1]
            print('f2=%g b=%+g I1=%g  Delta(3,11,7,9)=%+.4e = %.4f I1^2   Delta(2,11,5,10)=%.4f I1^2'%(f2,b,I1,D((3,11,7,9)),D((3,11,7,9))/I1**2,D((2,11,5,10))/I1**2))
