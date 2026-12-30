"""Check of the exactness argument (F6): monodromy relations for all coefficients, and the zeros of S_ij(eps) at orders eps^3..eps^6 (Arb balls)."""
import sij_own as s
from flint import acb, arb, fmpq, ctx
ctx.prec=500
Q=fmpq
s.KMAX=6; s.W=30
def T(j):
    d={}
    for k in range(0,8):
        for m in range(0,16):
            n=k+m; q=Q(1,2)+n; p=j+k+4*m; al=Q(p+1,3)-q
            if 6*al+4*k>s.W: continue
            c=acb(arb(s.poch_binom(n)*s.binom(n,k)*(-1)**m))*s.cusp(p,q)
            d[(al,k)]=d.get((al,k),acb(0))+c
    return d
def inv(A):
    a0=A[(Q(-1,6),0)]; X={(a+Q(1,6),k):v/a0 for (a,k),v in A.items() if (a,k)!=(Q(-1,6),0)}
    one={(Q(0),0):acb(1)}; R=dict(one); P=dict(one)
    for _ in range(40):
        P=s.mul(P,{q:-v for q,v in X.items()}); R=s.lin((1,R),(1,P))
        if not P: break
    return {(a+Q(1,6),k):v/a0 for (a,k),v in R.items()}
T0,T1,T2=T(0),T(1),T(2); pi=arb.pi(); one={(Q(0),0):acb(1)}
J0=T0; J1p=s.lin((1,T0),(1,T1)); J1=s.lin((1,J1p),(-pi,one)); J2=s.lin((1,T0),(2,T1),(1,T2))
print("terms",len(J0),len(J1p),len(J2))
# T^2X-TX+X=0 : exponents alpha = -+1/6 mod 1 ; X_C=X_B-X_A : conj(c) e^{-2 pi i al} = conj(c)-c
m=0; bad=[]
for name,X in (('J0',J0),('J1+pi',J1p),('J2',J2)):
    for (a,k),c in X.items():
        r=(6*a)%6 if hasattr(6*a,'__mod__') else None
        e=s.ephi(-2*a); d=(c.conjugate()*e-(c.conjugate()-c)); m=max(m,float(d.abs_upper()/(1+c.abs_upper())))
        z=s.ephi(2*a); t=z*z-z+1
        if float((t*c).abs_upper())>1e-100: bad.append((name,str(a),k))
print("X_C=X_B-X_A: max error",m,"; T^2-T+1=0 violated at",bad)
eps={(Q(0),1):acb(1)}; J3=s.lin((3,J1),(-2,J0),(acb(1)/4,s.mul(eps,J0)))
g0=inv(J0); g1=s.mul(J1,g0); r=s.mul(J2,g0); g2=s.lin((1,J2),(-1,s.mul(J1,g1))); g3=s.lin((1,J3),(-1,s.mul(J1,r)))
F={'0':g0,'1':g1,'2':g2,'3':g3,'r':r}
for k in range(1,7):
    S={i+j:s.S(F[i],F[j],k) for i in F for j in F}
    z=max(float(S[q].abs_upper()) for q in ('00','01','11','0r','1r','2r','3r','rr'))
    z2=float((S['12']+pi*S['02']).abs_upper()); z3=float((S['13']+pi*S['03']).abs_upper())
    print("order eps^%d: max of the eight zeros %.2e, |S12+pi S02| %.2e, |S13+pi S03| %.2e ; S02 = %s, S03 = %s, S22 = %s"%(k,z,z2,z3,S['02'].real.str(12),S['03'].real.str(12),S['22'].real.str(12)))
