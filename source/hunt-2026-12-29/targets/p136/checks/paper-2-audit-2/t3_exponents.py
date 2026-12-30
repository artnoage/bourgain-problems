# Exact check of the exponent inequalities of Sections 4-9.
# Write e=log(1/eps), g=log Gamma, M=log(mu^(-1/2)), L=log 2^m.  Constraints from (4.6),(4.7),(4.9):
#   g>0, 300 g <= 0.09 e, e <= M <= e+101.5 g, M+32g <= L < M+32g+log2.
# A monomial eps^a mu^b Gamma^c 2^(m d) has the logarithm -a e -2 b M + c g + d L.
# lhs <= rhs "with an absolute constant to spare" iff the difference is <= -delta*g on the cone with some delta>0.
# Since powers of (m+1) are absorbed by Gamma: (m+1)^2*C <= Gamma, so (m+1)^s counts as Gamma^(s/2).
from fractions import Fraction as F
rays=[]
for e,g in ((F(1),F(0)),(F(10000,3),F(1))):
    for k in (F(0),F(203,2)):
        M=e+k*g; L=M+32*g; rays.append((e,g,M,L))
def lg(t,r):
    e,g,M,L=r
    a,b,c,d=[F(str(x)) if isinstance(x,float) else F(x) for x in t]
    return -a*e-2*b*M+c*g+d*L
def le(name,lhs,rhs,slack=F(1,100)):
    """lhs,rhs: monomials (eps,mu,Gamma,2^m). require log lhs-log rhs <= -slack*g on all rays and <=0 at g=0 ray"""
    ok=True; worst=None
    for r in rays:
        d=lg(lhs,r)-lg(rhs,r); 
        if r[1]==0:
            if d>0: ok=False
        else:
            if d>-slack: ok=False
            worst=d if worst is None else max(worst,d)
    print(("ok    " if ok else "FAIL  ")+name+"   [worst exponent of Gamma: %s]"%(float(worst)))
    return ok
h=F(1,2)
R=[]
A=R.append
# Section 4
A(le("(4.9) mu^1/2 <= eps (equality case allowed)",(0,h,0,0),(1,0,0,0),slack=F(0)))
A(le("(4.9) eps <= mu^1/2 G^102",(1,0,0,0),(0,h,102,0)))
A(le("(4.9) eps^2 <= mu G^203 (no slack needed)",(2,0,0,0),(0,1,203,0),slack=F(0)))
A(le("(4.9) eps G^300 <= eps^0.9",(1,0,300,0),(F(9,10),0,0,0)))
A(le("2^m <= 2 eps^-1.05",(0,0,0,1),(F(-105,100),0,0,0)))
A(le("(4.20) (m+1) eps^2 Gamma^100 <= eps^1.5",(2,0,100+h,0),(F(3,2),0,0,0)))
# Section 5
A(le("(5.10) mu G^98 <= c (m+1)^-4 mu/varsigma",(0,1,98,0),(0,1,100-F(199,100),0)))  # (m+1)^4/c <= Gamma^2, with a little room
A(le("(5.13) Gamma^-24.5 <= Gamma^-24",(0,0,F(-49,2),0),(0,0,-24,0)))
A(le("(5.18) mu^-1/2 <= 2^m",(0,-h,0,0),(0,0,0,1)))
# Section 6
A(le("(6.12) (m+1) mu G^3/f_* <= mu^1/2 G^-36",(0,1-h,3-40+h,0),(0,h,-36,0)))
A(le("(6.12) (m+1) (mu G^3/f_*)^2 <= mu G^-73",(0,1,-74+h,0),(0,1,-73,0)))
A(le("(6.12) |D^2 psi| small",(0,h,-36,0),(0,0,0,0)))
A(le("Lemma 6.2: G^101 mu^1/2 <= eps^1/2",(0,h,101,0),(h,0,0,0)))
A(le("Lemma 6.2: R: |grad psi|^2 <= mu G^-70",(0,1,-73,0),(0,1,-70,0)))
A(le("Lemma 6.2: R: (m+1) eps^1/2 mu G^3 <= mu G^-70",(h,1,3+h,0),(0,1,-70,0)))
A(le("Lemma 6.2: f_*/kappa <= eps^2/3",(1,0,41,0),(F(2,3),0,0,0)))
A(le("Lemma 6.2: G^102 eps^2 <= eps^2/3",(2,0,102,0),(F(2,3),0,0,0)))
A(le("Lemma 6.2: (m+1) mu^2 G^6/(mu G^98) <= mu G^-91",(0,1,6-98+h,0),(0,1,-91,0)))
A(le("Lemma 6.2: slow error mu G^3 (m+1)^1/2 <= mu G^4",(0,1,3+F(1,4),0),(0,1,4,0)))
A(le("Lemma 6.2: remaining errors mu G^-70 <= e=mu G^-64",(0,1,-70,0),(0,1,-64,0)))
A(le("Lemma 6.2(b): (m+1) mu G^3 <= mu G^5",(0,1,3+h,0),(0,1,5,0)))
A(le("Lemma 6.2(b): (m+1) eps^4 <= mu G^-70",(4,0,h,0),(0,1,-70,0)))
A(le("Lemma 6.2(b): mu G^-73 <= e",(0,1,-73,0),(0,1,-64,0)))
# Section 7
A(le("Lemma 7.1: b>=G^-6/(2(m+1))>=G^-7",(0,0,-7,0),(0,0,-6-h,0)))
A(le("Lemma 7.1: |k.Q0|<=C G^-24 <= b",(0,0,-24,0),(0,0,-7,0)))
A(le("Lemma 7.1: 1 <= G^49/2",(0,0,0,0),(0,0,49,0)))
A(le("Lemma 7.2: 1/(l_i mu^1/2 G^49)<=1",(0,-h,-49,-1),(0,0,0,0)))
A(le("Lemma 7.2: (m+1) mu^1/2 <= mu^1/2 G",(0,h,h,0),(0,h,1,0)))
A(le("Lemma 7.2: |x(s)|: (m+1)^1/2 mu^1/2 small",(0,h,F(1,4),0),(0,0,0,0)))
A(le("Lemma 7.2: (m+1) mu G^3 l <= mu^1/2 G^4",(0,1-h,3+h,0),(0,h,4,0)))
A(le("Lemma 7.2: G^3-98 small",(0,0,-95,0),(0,0,0,0)))
A(le("Lemma 7.2: mu G^4 G^-24/(mu^1/2 G^49)<= mu^1/2 G^-30",(0,1-h,4-24-49,0),(0,h,-30,0)))
A(le("Lemma 7.2: e 2^m <= mu^1/2 G^-30",(0,1,-64,1),(0,h,-30,0)))
# Section 8
A(le("(8.1) e 2^m <= mu^1/2 G^-31",(0,1,-64,1),(0,h,-31,0)))
A(le("(8.2) mu^1/2 G^4 <= mu^1/2 G^5",(0,h,4,0),(0,h,5,0)))
A(le("Lemma 8.1: mu G^5 2^m <= mu^1/2 G^38",(0,1,5,1),(0,h,38,0)))
A(le("Lemma 8.1: mu^1/2 G^38 << mu^1/2 G^49",(0,h,38,0),(0,h,49,0)))
A(le("Lemma 8.1: mu^1/2 G^5 << mu^1/2 G^49",(0,h,5,0),(0,h,49,0)))
A(le("Lemma 8.1(b): e 2^m <= mu^1/2 G^5",(0,1,-64,1),(0,h,5,0)))
A(le("Lemma 8.1(b): eps G^5 <= eps^0.9",(1,0,5,0),(F(9,10),0,0,0)))
A(le("Prop 8.2: G^-26 >= G^-27 with room",(0,h,-27,0),(0,h,-26,0)))
A(le("Prop 8.2: G^-3 <= c G^-2",(0,h,-3,0),(0,h,-2,0)))
A(le("Prop 8.2: B on G' : G^(4-12), G^-12 <= G^-7",(0,h,-8,0),(0,h,-7,0)))
A(le("Prop 8.2: (m+1) 2^-m <= mu^1/2 G^-31",(0,0,h,-1),(0,h,-31,0)))
A(le("Prop 8.2: (m+1)^3/2 eps^2 <= mu^1/2 G^-31",(2,0,F(3,4),0),(0,h,-31,0)))
A(le("Prop 8.2: G^-7 << G^-3",(0,0,-7,0),(0,0,-3,0)))
A(le("Prop 8.2: G^-30 << G^-27",(0,0,-30,0),(0,0,-27,0)))
# Section 9
A(le("(9.1) eps^1/4 <= eps^1/8 G^-101",(F(1,4),0,0,0),(F(1,8),0,-101,0)))
A(le("(9.3) eps^-2 4^m <= eps^-4 G^268 (T)",(-2,0,0,2),(-4,0,268,0)))
print("ALL OK" if all(R) else "SOME FAIL", len(R))
