"""Condition (Q1): Phi_3,Phi_4,Phi_5 have no common isotropic vector.  N_0(l)V=W(A+D(l))^-1, F_0=(A^*+Dbar(m))^-1 G (A+D(l))^-1."""
from cert_cond import *
i_=J; p_=PI
T3={(0,1,1,0):i_/3,(1,0,0,1):-i_/3}
T4={(0,1,1,0):-p_/2+i_,(1,0,0,1):-p_/2-i_,(0,1,1,1):i_/4,(0,1,2,0):i_/2,(0,2,1,0):i_/2,(1,0,0,2):-i_/2,(1,0,1,1):-i_/4,(1,1,0,1):-i_/4,(1,1,1,0):i_/4,(2,0,0,1):-i_/2}
T5={(0,1,1,0):-2*p_-7*i_*p_**2/15+4*i_,(1,0,0,1):-2*p_-4*i_+7*i_*p_**2/15,(0,1,1,1):-2*p_/5+i_,(0,1,2,0):-4*p_/5+2*i_,(0,2,1,0):-6*p_/5+2*i_,(1,0,0,2):-6*p_/5-2*i_,(1,0,1,1):-3*p_/5-i_,
 (1,1,0,1):-2*p_/5-i_,(1,1,1,0):-3*p_/5+i_,(2,0,0,1):-4*p_/5-2*i_,(0,1,1,2):i_/5,(0,1,2,1):2*i_/5,(0,1,3,0):3*i_/5,(0,2,1,1):2*i_/5,(0,2,2,0):4*i_/5,(0,3,1,0):3*i_/5,(1,0,0,3):-3*i_/5,(1,0,1,2):-2*i_/5,(1,0,2,1):-i_/5,
 (1,1,0,2):-2*i_/5,(1,1,2,0):2*i_/5,(1,2,0,1):-i_/5,(1,2,1,0):2*i_/5,(2,0,0,2):-4*i_/5,(2,0,1,1):-2*i_/5,(2,1,0,1):-2*i_/5,(2,1,1,0):i_/5,(3,0,0,1):-3*i_/5}
def phis(A,Gm,d):
    """series of (A^*+Dbar(m))^-1 G (A+D(l))^-1 in monomials, total degree <=4"""
    def ser(A,d,n):     # list over words: [(matrix entry (a,b), word)], (A+D)^-1 = D^-1 - D^-1 A D^-1 + ...
        out=[]
        for a in (0,1):
            paths=[(a,(a,),1/d[a])]
            for deg in range(1,n+1):
                for (e,w,cf) in paths: out.append((a,e,w,cf))
                paths=[(e2,w+(e2,),-cf*A[e,e2]/d[e2]) for (e,w,cf) in paths for e2 in (0,1)]
        return out
    R=ser(A,d,3); Ph=[acb_mat(2,2) for _ in range(3)]
    Lft=[(e,a,w,cf.conjugate()) for (a,e,w,cf) in ser(A,d,3)]      # (A^*+Dbar)^-1 = ((A+D)^-1)^* : entry (e,a) = conj entry (a,e)
    for (a,b,w,cf) in Lft:
        for (g,h,w2,cf2) in R:
            if len(w)+len(w2)>4: continue
            key=(w.count(0),w.count(1),w2.count(0),w2.count(1)); co=cf*Gm[b,g]*cf2
            for k,T in enumerate((T3,T4,T5)):
                if key in T: Ph[k][a,h]=Ph[k][a,h]+co*T[key]
    return Ph
def q1(Ph):
    rows=[]
    for P in Ph:
        nn=abs(P[0,1])+abs(P[0,0])+abs(P[1,1]); rows.append([P[0,0].real/nn,P[1,1].real/nn,2*P[0,1].real/nn,-2*P[0,1].imag/nn])
    n=[(-1)**j*acb_mat([[r[i] for i in range(4) if i!=j] for r in rows]).det() for j in range(4)]
    return n[0]*n[1]-n[2]*n[2]-n[3]*n[3],n
def geom(c,M0):
    V=bm([[c.u[0][i],c.u[1][i]] for i in range(4)]); d=[c.eps[k].ball()/(2*PI*(arb(c.sH[k].numerator)/c.sH[k].denominator)*(arb(c.n2[k].numerator)/c.n2[k].denominator)) for k in (0,1)]
    Mi=M0.inv(); A=(H_(V)*Mi*V).inv(); W=Mi*V*A; return A,H_(W)*W,d
def L6():
    F=Fr
    return {'SS, K11K22>0':coinA(1,1,F(5,4),F(1,2),F(1,2),F(-1,3),F(1,2),F(1,3)),'SS, K11K22<0':coinA(1,-1,F(3,4),F(1,2),F(1,2),F(-1,3),F(1,2),F(1,3)),
     'EE(A) det>0':coinA(1,1,F(3,5),F(2,5),F(1,2),F(-1,3),F(1,2),F(1,3)),'EE(A) det<0':coinA(1,1,F(3,5),F(6,5),F(1,2),F(-1,3),F(1,2),F(1,3)),
     'EE(B) lam K33>|mu|^2':coinB(1,1,G(F(1,2),1),G(F(1,5),F(1,7)),1,F(1,3),F(1,2)),'EE(B) lam K33<|mu|^2':coinB(1,1,G(F(1,2),1),G(F(1,5),F(1,2)),F(-1,2),F(1,3),F(1,2))}
if __name__=='__main__':
    for n,c in L6().items():
        r,x=conditions(c,show=False); A,Gm,d=geom(c,x['M0']); Ph=phis(A,Gm,d)
        assert (Ph[0]-x['Phi3'])[0,1].contains(acb(0)) and all(P[0,1].overlaps(P[1,0].conjugate()) and P[0,0].imag.contains(0) and P[1,1].imag.contains(0) for P in Ph)
        v,nv=q1(Ph); print(n,'Q1:',v.str(8),'OK' if nz(v) else 'FAIL',[e.real.str(5) for e in nv])
