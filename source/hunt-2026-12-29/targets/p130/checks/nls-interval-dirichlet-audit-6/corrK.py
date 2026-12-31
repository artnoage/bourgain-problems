#!/usr/bin/env python3
"""Prediction for the runs E2, E3, E4 with the divisor of the TRUNCATED system of K modes (K is read from the header of the data file).
(3.19) belongs to the full system. With K=12 the virtual mode 13 is missing for j=11; it contributes about -(b I_1)^2/48 to omega_11.
Therefore the divisor at the standing wave of the mode 1 (I_1 given, all other actions -> 0) is computed exactly with K modes,
and its change with I_3 and x is taken from (3.19) and the f_2-terms (leading part: -(b/2) kappa.I).
The initial value of the mode 3 is corrected by the forced component of the standing wave (I_3 in normal form coordinates).
usage: corrK.py file ...      or      corrK.py scan K b   (prediction only)"""
import re,sys,numpy as np
import post_E2 as P
from run_dyn import Delta as D0
Q=(3,11,7,9)
def standing(K,I1,b,f2,n=768):
    x=np.pi*(np.arange(n)+.5)/n; j=np.arange(1,K+1); Phi=np.sqrt(2)*np.sin(np.outer(x,j))
    p=np.zeros(K); p[0]=np.sqrt(I1); mu=1+1.5*b*I1
    for it in range(60):
        u=Phi@p; g=(b*u**2+f2*u**4)*u; dg=3*b*u**2+5*f2*u**4
        F=np.concatenate([j**2*p+(Phi.T@g)/n-mu*p,[p@p-I1]])
        J=np.zeros((K+1,K+1)); J[:K,:K]=np.diag(j**2-mu)+(Phi.T*dg)@Phi/n; J[:K,K]=-p; J[K,:K]=2*p
        d=np.linalg.solve(J,-F); p+=d[:K]; mu+=d[K]
        if abs(d).max()<1e-15: break
    u=Phi@p; Lp=np.diag(j**2-mu)+(Phi.T*(3*b*u**2+5*f2*u**4))@Phi/n; Lm=np.diag(j**2-mu)+(Phi.T*(b*u**2+f2*u**4))@Phi/n
    return mu+np.sqrt(np.maximum(np.sort(np.linalg.eigvals(Lm@Lp).real),0)),p
def pred(K,I1,I3,small,b,f2):
    w,p=standing(K,I1,b,f2); ex=w[2]+w[10]-w[6]-w[8]
    I=np.full(12,1e-10); I[0]=I1; s=ex-D0(I,b,f2,Q)
    J3=(np.sqrt(I3)-p[2]*np.sign(p[0]))**2
    old=P.Delta; P.Delta=lambda I,b,f2,Q:D0(I,b,f2,Q)+s
    try: r=P.predict(I1,J3,small,b,f2)
    finally: P.Delta=old
    return r+(ex,)
if __name__=='__main__':
    if sys.argv[1]=='scan':
        K=int(sys.argv[2]); b=float(sys.argv[3])
        for I3 in (1e-4,2e-4,3e-4,3.5e-4,4e-4,4.5e-4,5e-4,6e-4,7e-4,7.5e-4,8e-4,8.5e-4,9e-4,9.5e-4,1e-3,1.1e-3,1.2e-3,1.5e-3,2e-3):
            D,p,ex=pred(K,0.1,I3,1e-4,b,0.1); print('K=%d b=%+g I_3=%.3e  Delta_0=%+.3e  exchange %.3f'%(K,b,I3,D,p))
        sys.exit()
    for fn in sys.argv[1:]:
        for l in open(fn):
            if l.startswith('# E2'):
                K=int(re.search(r'1\.\.(\d+)',l).group(1)); f2=float(re.search(r'f2=([^,]+),',l).group(1)); I1=float(re.search(r'I_1=([^,]+),',l).group(1)); sm=float(re.search(r'I_11=([^,]+),',l).group(1))
                print('# %s: modes 1..%d, I_1=%g, I_7=I_9=I_11=%g, f_2=%g; divisor at the standing wave: b=-1 %+.4e, b=+1 %+.4e'%(fn,K,I1,sm,f2,pred(K,I1,1e-3,sm,-1.,f2)[2],pred(K,I1,1e-3,sm,1.,f2)[2]))
                print('#  b  I_3        Delta_0      exchange (max-min of I_11)/I_11: observed  predicted')
            if l.startswith('#') or not re.match(r'\s*-?1 ',l): continue
            t=l.split(); b=float(t[0]); I3=float(t[1]); D,p,_=pred(K,I1,I3,sm,b,f2)
            print('%3g  %.3e  %+.3e    %s    %.3f'%(b,I3,D,t[3],p),flush=True)
