"""No pole of the rational functions R_+-(t) of (8.4) lies on its path of integration; prints the exact data of the eight pair coins."""
import sys; sys.path.insert(0,'.')
from cert_q1 import *
from cert_c0cond import C0coin
F=Fr
def onpath(p,side): return p.i==0 and p.r*side>0
for n,s in L6().items():
    s.points(); bad=[]; out={}
    X0,v0=s.X0,s.v0; t3,t4=I-v0,-I-v0
    for side in (1,-1):
        tau=s.tau_in(side); P=[(X0-I)/tau,(X0+I)/tau,t3,t4,(X0+I)/s.tau[0],(X0+I)/s.tau[1]]
        bad+=[p for p in P if onpath(p,side)]
        out[side]=(tau,P)
    print(n,'typ',''.join(s.typ),'tau',s.tau,'chosen',out[1][0],out[-1][0],'poles on path:',bad); print('   K12..',s.p.r,s.q.r,s.c12,'G1',s.G1,'G2',s.G2,'h',s.h,'| u2',s.u[1],'|u2|^2',s.n2[1],'H1',s.H[0],'H2',s.H[1])
for q0 in (10,-10):
    s=C0coin(F(1),F(1,2),F(1),F(7,10),F(q0),F(1,3)); s.points(); s.M0(); bad=[]
    t3,t4=I-s.v0,-I-s.v0
    for side in (1,-1):
        P=[t3,t4]+s.rt[-1]+(s.rt[1] if s.fin[side] else []); bad+=[p for p in P if onpath(p,side)]
    print('C0',q0,'finite root on side',s.fin,'roots',s.rt,'poles on path:',bad); print('   c12',s.c12,'G1',s.G1,'G2',s.G2,'h',s.h,'| u2',s.u[1],'|u2|^2',s.n2[1],'H1',s.H[0],'H2',s.H[1],'dl',2*(s.u[1][1]-s.u[1][0]).r)
