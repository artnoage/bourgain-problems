# Phi_3,Phi_4,Phi_5 assembled from the table of 8.4 versus P_1(L) = - sum_j delta_1(L+2 pi i j) computed numerically
from prop63 import *
import itertools
pi=np.pi
T3={(0,1,1,0):1j/3}
T4={(0,1,1,0):-pi/2+1j,(0,1,1,1):.25j,(0,1,2,0):.5j,(0,2,1,0):.5j,(1,1,1,0):.25j}
T5={(0,1,1,0):-2*pi-7j*pi**2/15+4j,(0,1,1,1):-2*pi/5+1j,(0,1,2,0):-4*pi/5+2j,(0,2,1,0):-6*pi/5+2j,(1,1,1,0):-3*pi/5+1j,(0,1,1,2):.2j,(0,1,2,1):.4j,(0,1,3,0):.6j,
    (0,2,1,1):.4j,(0,2,2,0):.8j,(0,3,1,0):.6j,(1,1,2,0):.4j,(1,2,1,0):.4j,(2,1,1,0):.2j}
def val(T,p):
    if p in T: return T[p]
    q=(p[2],p[3],p[0],p[1]); return np.conj(T[q]) if q in T else 0
def inv_series(Ap,d,nmax):
    """(A'+D(l))^{-1} = sum over words: dict (q1,q2)->2x2 coefficient, up to total degree nmax"""
    Di=[np.array([[1/d[0],0],[0,0]]),np.array([[0,0],[0,1/d[1]]])]   # coefficient of 1/l1, 1/l2 in D^{-1}
    cur={(1,0):Di[0].astype(complex),(0,1):Di[1].astype(complex)}; tot=dict(cur)
    for n in range(2,nmax+1):
        new={}
        for (q1,q2),A in cur.items():
            for k in range(2):
                q=(q1+1,q2) if k==0 else (q1,q2+1)
                new[q]=new.get(q,0)-A@Ap@Di[k]
        for q,A in new.items(): tot[q]=tot.get(q,0)+A
        cur=new
    return tot
def Phis(Ap,GW,d):
    S=inv_series(Ap,d,3); out=[np.zeros((2,2),complex) for _ in range(3)]
    for (q1,q2),B in S.items():
        for (p1,p2),C in S.items():
            if p1+p2+q1+q2>4: continue
            coef=H(C)@GW@B      # coefficient of m1^-p1 m2^-p2 l1^-q1 l2^-q2
            for k,T in enumerate((T3,T4,T5)): out[k]+=coef*val(T,(p1,p2,q1,q2))
    return out
for case,kind in [(1,'saddle'),(1,'ext'),(2,'saddle')]:
    m=ExactModel(33,case,kind)
    V,F,M0=m.V0,m.F0,m.M0; Mi=inv(M0); Ap=inv(H(V)@Mi@V); W=Mi@V@Ap; GW=H(W)@W
    D0=H(F)@M0@F; Vd=V@inv(H(V)@V); W2=Vd-F@inv(D0)@H(F)@M0@Vd; A2=H(Vd)@M0@W2
    print(case,kind,'8.4 versus 6.4 definitions of A\',W : %.1e %.1e'%(norm(Ap-A2),norm(W-W2)))
    P3,P4,P5=Phis(Ap,GW,m.d)
    print('   Hermitian defects',['%.1e'%norm(P-H(P)) for P in (P3,P4,P5)],' sizes',['%.3g'%norm(P) for P in (P3,P4,P5)])
    for L in [-200+100j,-400+200j,-800+400j,-300+2000j]:
        P1=Psums(m,L,0,J=20)[0][:2,:2]
        r3=norm(P1*L**3-P3); r4=norm((P1*L**3-P3)*L-P4); r5=norm(((P1*L**3-P3)*L-P4)*L-P5)
        print('   L=',L,'  |L^3P1-Phi3|=%.2e  |..L-Phi4|=%.2e  |..L-Phi5|=%.2e  (last * |L| = %.3g)'%(r3,r4,r5,r5*abs(L)))
