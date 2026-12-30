#!/usr/bin/env python3
"""Audit B: exact bookkeeping of all comparisons of powers in 15.7-15.10 of NOTE-PART-3.md.
Every quantity is a monomial  eps^a * Lam^b * rho^c * (m+1)^d  (Lam = Lambda_*).
Admissible region (logs in units of log Lam):
   E = log(1/eps)/log Lam >= 10^4/3      (Lam <= Omega^3 <= eps^(-3/10^4))
   R = log(1/rho)/log Lam in [0,1]       (rho^-1 = Omega^2 <= Lam)
   M = log(m+1)/log Lam   in [0,1/2]     ((m+1)^2 << Lam; in fact m+1 <= 2 ell <= 2 Lam^(1/3))
A claim  LHS <= RHS  (LHS with an arbitrary absolute constant) holds for small eps iff
log(LHS/RHS)/log Lam < 0 on the whole region; if the maximum is 0 at M=1/2 only, it is covered by
C(m+1)^2 <= Lam for every C.  All numbers are Fractions: exact arithmetic."""
from fractions import Fraction as Fr
from itertools import product

class Mono:
    def __init__(s,eps=0,lam=0,rho=0,m=0): s.v=tuple(Fr(x) for x in (eps,lam,rho,m))
    def __mul__(s,o): return Mono(*[a+b for a,b in zip(s.v,o.v)])
    def __truediv__(s,o): return Mono(*[a-b for a,b in zip(s.v,o.v)])
    def __pow__(s,p): return Mono(*[a*Fr(p) for a in s.v])
    def logmax(s):
        a,b,c,d=s.v   # log = -a E + b - c R + d M
        if a<0: return None      # unbounded
        best=None
        for R,M in product((Fr(0),Fr(1)),(Fr(0),Fr(1,2))):
            val=-a*Fr(10000,3)+b-c*R+d*M
            if best is None or val>best[0]: best=(val,R,M)
        return best
one=Mono(); eps=Mono(eps=1); L=Mono(lam=1); rho=Mono(rho=1); mp=Mono(m=1)     # mp = m+1
g=L**-100; w=g**2*rho**3*eps**2; sw=w**Fr(1,2); L1=w**Fr(-1,2)
two_m=L1*L**32                    # 2^m  (up to a factor in [1,2))
omf=sw*L**40; e=w*L**-64; lam_st=L**-2*w/g; slam=lam_st**Fr(1,2)
h=Fr(1,2)
assert (lam_st/(w*L**98)).v==(0,0,0,0) and (L1*slam/(L**49)).v==(0,0,0,0)
wjmax=eps**2*g**2                 # w_j <= eps^2 g^2 rho_j^3 <= eps^2 g^2  (rho_j<=1)
chi=mp*(w*L**3)/omf; gradchi2=mp*(w*L**3)**2/omf**2
Qc=L**-24                         # |Q| on the set calG
Rem=w*L**-70
barG=sw*L**-3; barGp=sw*L**-27; edge=two_m
claims=[
 # (name, LHS, RHS)
 ("(15.7) w^1/2<=eps",sw,eps),
 ("(15.7) eps^2<=w Lam^203",eps**2,w*L**203),
 ("(15.7) eps Lam^300<=eps^(9/10)",eps*L**300,eps**Fr(9,10)),
 ("(15.11) w_j<=w Lam^3",wjmax,w*L**3),
 ("(15.11) w/g <= W_k (rho^3 eps^2 g)",w/g,eps**2*g*rho**3),
 ("(15.13) Hessian (m+1) eps^2/g <= eps^(3/2)",mp*eps**2/g,eps**Fr(3,2)),
 ("(15.13) sum of coefficients (m+1) eps^2 <= eps^(3/2)",mp*eps**2,eps**Fr(3,2)),
 ("(15.21) (m+1)^4 <= Lam^2",mp**4,L**2),
 ("(15.22) |Q|<=Lam^-24: (w^1/2/slam)^1/2",(sw/slam)**h,L**-24),
 ("(15.29) chi",chi,sw*L**-36),
 ("(15.29) |grad chi|^2",gradchi2,w*L**-73),
 ("(15.29) |D^2 chi|<=1/2",w*L**3/omf,one),
 ("15.2 |grad w_k . grad chi|<= eps^1/2 |w_k|: 1/(g rho) * |grad chi|",gradchi2**h/(g*rho),eps**h),
 ("(15.30) R, second order",gradchi2,Rem),
 ("(15.30) R, first order",mp*eps**h*w*L**3,Rem),
 ("15.2 slow: Lam*omega_f <= eps^1/2",omf/rho,eps**h),
 ("15.2 slow: regular modes, C(m+1)^1/2 eps^2/rho",mp**h*eps**2/rho,eps**h),
 ("15.2 slow: weak modes C(m+1)^1/2 eps^2/(g rho)",mp**h*eps**2/(g*rho),eps**h),
 ("15.2(a) sum of eps^1/2 w_j <= w Lam^-70",mp*eps**h*w*L**3,Rem),
 ("15.2(a) absorption (m+1) w^2 Lam^6/lam_* <= w Lam^-91",mp*w**2*L**6/lam_st,w*L**-91),
 ("15.2(a) total <= e",Rem,e), ("15.2(a) total' <= e",w*L**-91,e),
 ("15.2(a) upper: w Lam^3 (m+1)^1/2 <= w Lam^4",w*L**3*mp**h,w*L**4),
 ("15.2(b) (m+1) w Lam^3 <= w Lam^5",mp*w*L**3,w*L**5),
 ("15.2(b) |r|^2: (m+1) eps^4 <= w Lam^-70",mp*eps**4,Rem),
 ("15.2(b) |r|^2: |grad chi|^2 <= e",gradchi2,e),
 ("15.4 first: L1 slam >= 1",one,L1*slam),
 ("15.4 second: (m+1) Lam^-1/2 <= 1",mp*L**-h,one),
 ("15.4 second: (m+1) Lam^-24 << Lam^-6",mp*L**-24,L**-6),
 ("15.5 (m+1)/L1 <= w^1/2 Lam",mp/L1,sw*L),
 ("15.5 1 <= l slam",one,L1*slam),
 ("15.5 |tau|: (m+1)^1/2 w^1/2 <= 1/10",mp**h*sw,one),
 ("15.5 potential: w Lam^3 (m+1) L1 <= w^1/2 Lam^4",w*L**3*mp*L1,sw*L**4),
 ("15.5 potential, Q-part: w Lam^3/lam_* <= 1",w*L**3/lam_st,one),
 ("15.5 linear |Q|: w Lam^4 |Q0|/slam <= w^1/2 Lam^-31",w*L**4*Qc/slam,sw*L**-31),
 ("15.5 e*l <= w^1/2 Lam^-31",e*edge,sw*L**-31),
 ("15.5 sum <= w^1/2 Lam^-30",sw*L**-31,sw*L**-30),
 ("15.6(a) (m+1)^1/2 <= L1",mp**h,L1),
 ("15.6(a) E_+ <= w^1/2 Lam^5",sw*L**4,sw*L**5),
 ("15.6(a) loss w Lam^5 2^m <= w^1/2 Lam^38",w*L**5*edge,sw*L**38),
 ("15.6(a) loss << gain w^1/2 Lam^49",sw*L**38,slam),
 ("15.6(a) (15.39) << gain",sw*L**5,slam),
 ("15.6(b) e sigma <= w^1/2 Lam^5",e*edge,sw*L**5),
 ("15.6(b) (w^1/2 Lam^5)^(1/3) <= eps^(1/4)",(sw*L**5)**Fr(1,3),eps**Fr(1,4)),
 ("15.6(b) |grad chi| + (m+1)^1/2 eps^2 <= 2 eps",gradchi2**h,eps),
 ("15.6(b) (m+1)^1/2 eps^2 <= eps",mp**h*eps**2,eps),
 ("15.10 barrier at dG: w^1/2 Lam^-2 >= w^1/2 Lam^-3",barG,sw*L**-2),
 ("15.10 barrier outside G' (y): Lam^-26 >= Lam^-27",barGp,sw*L**-26),
 ("15.10 barrier outside G' (Q): Lam^-12 >= Lam^-27",barGp,sw*L**-12),
 ("15.10 E_+ on G': Lam^(4-12) <= Lam^-7",sw*L**-8,sw*L**-7),
 ("15.10 E_+ good neighbours << barrier dG",sw*L**-7,barG),
 ("15.10 corner gain (m+1) 2^-m <= w^1/2 Lam^-31",mp/two_m,sw*L**-31),
 ("15.10 corner gain (m+1)^(3/2) eps^2 <= w^1/2 Lam^-31",mp**Fr(3,2)*eps**2,sw*L**-31),
 ("15.10 corner gain << barrier outside G'",sw*L**-31,barGp),
 ("15.10 errors Lam^-30 << barrier outside G'",sw*L**-30,barGp),
 ("15.10 chi: 2 sup|chi| << barrier outside G'",sw*L**-36,barGp),
 ("15.11 eps^(1/4) <= eps^(1/8) g rho",eps**Fr(1,4),eps**Fr(1,8)*g*rho),
 ("15.11 time 4^m <= eps^-2 Lam^268 (with constant)",two_m**2,eps**-2*L**268),
]
bad=0
for n,l,r in claims:
    lm=(l/r).logmax()
    if lm is None: st="UNBOUNDED"; bad+=1
    elif lm[0]<0:  st="ok   margin Lam^(%s)"%(str(lm[0]) if lm[0]>-1000 else "%.0f"%float(lm[0]))
    elif lm[0]==0: st="ok*  (equality in powers at R=%s, M=%s)"%(lm[1],lm[2])
    else: st="FAILS by Lam^%s at R=%s M=%s"%lm; bad+=1
    print("%-75s %s"%(n,st))
print("\nnumber of failures:",bad)
