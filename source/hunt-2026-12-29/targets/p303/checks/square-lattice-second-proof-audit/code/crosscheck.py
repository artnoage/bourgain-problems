import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE+'/../../../code/square-lattice-second-proof')
sys.argv=['x','1','0']
import numpy as np
from coinfix import *
def herm_(rng):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2
    H-=np.trace(H).real/4*np.eye(4); return H/np.linalg.norm(H)
rng=np.random.default_rng(1)
sys.path.insert(0,HERE)
import geohp as G
from flint import acb, acb_mat, ctx, arb
ctx.prec=256
for t in range(6):
    C=haar(rng); K=Coin2(C)
    if len(K.real_crit())==16: continue
    H=herm_(rng)
    A=G.normalise(G.unitarise(acb_mat([[acb(C[i,j].real,C[i,j].imag) for j in range(4)] for i in range(4)])))
    B=G.midmat(acb_mat([[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]))
    B=G.midmat((B+G.dagger(B))*acb(0.5)); tr=sum((B[i,i] for i in range(4)),acb(0))/4
    B=G.midmat(acb_mat([[B[i,j]-(tr if i==j else 0) for j in range(4)] for i in range(4)]))
    P=G.Pt(A)
    e=G.shoot(P,B)
    ph=""
    # phase at the event
    if e[4]=="io":
        Q=G.Pt(G.midmat(A*G.expi(B,e[1])))
        g,i,j,gab=G.relgap(Q.z)
        th=float(((Q.z[i]+Q.z[j])/2).arg().mid())
        L=sorted((float(Q.z[k].arg().mid()),Q.kind[k]) for k in range(16) if Q.kind[k] in "se")
        n=[k for k in range(len(L)) if L[k][0]<th]
        k=(max(n) if n else len(L)-1)
        ph="between letters %s and %s, arg %.4f"%(L[k][1],L[(k+1)%len(L)][1],th%(2*np.pi))
    print("coin",t,"r",P.r,G.word(P),":",e[0],"at s = %.4f"%float(e[1]),"relgap %.1e ratio %.6g"%(e[2],e[3]),ph,flush=True)
    if t==4:
        for s in (0.124,float(e[1]),0.126):
            Q=G.Pt(G.midmat(A*G.expi(B,arb(s))))
            L=[(float(Q.z[k].arg().mid())%(2*np.pi),float(abs(Q.z[k]).mid()),Q.kind[k]) for k in range(16)]
            print(s,sorted([x for x in L if abs(x[0]-4.8557)<0.08]))
        K1=Coin2(C@(lambda e_,V:(V*np.exp(1j*0.126*e_))@V.conj().T)(*np.linalg.eigh(H)))
        ok,f,L1=check(K1); print(f,L1)
        print(sorted([(abs(w),np.angle(w)%(2*np.pi)) for X,Y,w in K1.complex_crit()]))
