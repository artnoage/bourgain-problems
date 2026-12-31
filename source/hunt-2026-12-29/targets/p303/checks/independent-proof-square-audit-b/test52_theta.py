"""Test of (5.2)/(5.3) with theta != 0: residual of M(omega+s;C(tau)) after the first terms, both signs of t, real and complex s."""
import mpmath as mp, pickle
from drv import *; from walls import *; from test52_t0 import phi_k
import localdata as ld
mp.mp.dps=80
Kd=pickle.load(open("K_fit.pkl","rb")); K=mp.matrix(4,4)
for q in range(16): K[q//4,q%4]=mp.mpc(*Kd[q])
L=ld.L; u0,u1,u2,w1=L["u0"],L["u1"],L["u2"],L["w1"]
A00=u0*u0.H; A10=u0*u1.H+u1*u0.H
def phi(m,l,th,N=60): return mp.fsum(phi_k(m,l,k)*th**k for k in range(N))
for sgn in (1,-1):
    prev={}
    for e in ('0.04','0.02','0.01','0.005'):
        eps=mp.mpf(e); tau=sgn*eps**4/c1; c=crit(tau); t=c['t']
        row=[]
        for (r,ar) in ((2,0),(2,'pi/6'),(2,'pi/12'),(1.7,'pi/9')):
            al={'pi/6':mp.pi/6,'pi/12':mp.pi/12,'pi/9':mp.pi/9}.get(ar,mp.mpf(0))
            vs=r*eps*mp.expj(al); s=vs**6
            if ar in (0,'pi/6'): s=mp.mpc(mp.re(s),0)
            th=t/vs**4
            M=Ms(c['C'],[c['om']+s],prec=280)[0]
            res=M-(mp.pi*A00*phi(0,0,th)/vs+K+mp.pi*A10*phi(1,0,th)*vs)
            row.append(mp.norm(res))
        print("sign",sgn,"eps",e," residual:",[mp.nstr(x,5) for x in row]," ratios:",[mp.nstr(prev[i]/x,4) for i,x in enumerate(row)] if prev else "")
        prev=dict(enumerate(row))
