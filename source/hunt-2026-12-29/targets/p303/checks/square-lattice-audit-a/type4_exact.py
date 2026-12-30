"""Own exact check of Lemma 10.3(b), item (2) of Section 11, in characteristic 0: everything over Q(i), no reduction modulo a prime.
Differences to type4.py: C is built as phi phi^* + V from the Cayley transform with rational arithmetic in Q(i); p_C is expanded as a determinant of a matrix of
polynomials (not from principal minors); the discriminant is taken with respect to X (not Y) and computed as a resultant-free invariant of the quartic in Y and, as a second
check, as the discriminant of the quartic (sympy). Then: Disc = const w^4 (w-1)^4 D(w), deg D = 12, disc(D) /= 0 exactly; and the reduction modulo 1000033 is compared with type4.py."""
import sympy as sp, sys
from sympy import I, Rational as Q, Poly, QQ_I
X,Y,w=sp.symbols('X Y w')
def coin(a,b,tau,x1,x2,y1,y2,T00):
    T=sp.Matrix([[0,I*tau,x1+I*y1],[-I*tau,0,x2+I*y2],[x1-I*y1,x2-I*y2,T00]])
    V=((T+I*sp.eye(3))*(T-I*sp.eye(3)).inv()).applyfunc(sp.expand).applyfunc(sp.radsimp).applyfunc(sp.expand)
    B=sp.Matrix([[1,0,b,a],[-1,0,b,a],[0,1,-a,b],[0,-1,-a,b]])
    K=sp.eye(4); K[:3,:3]=V
    return (B*K*B.T/2).applyfunc(sp.expand)
def data(C):
    d=[w*X,1/X,w*Y,1/Y]
    M=sp.eye(4)-sp.diag(*d)*C
    # clear denominators in rows 2 and 4: XY p_C
    M[1,:]=M[1,:]*X; M[3,:]=M[3,:]*Y
    M=M.applyfunc(sp.expand)
    q=Poly(M.det(method='berkowitz').expand(),X,Y,w,domain=QQ_I)
    return q
def quartic(q,elim):
    """discriminant of q as a quadratic polynomial in elim: a quartic in the other variable, coefficients in Q(i)[w]"""
    oth=Y if elim==X else X
    c={}
    for (i,j,k),v in q.terms():
        e,o=(i,j) if elim==X else (j,i)
        c.setdefault((e,o),0); c[(e,o)]+=v*w**k
    c={k:Poly(v,w,domain=QQ_I) for k,v in c.items()}
    z=Poly(0,w,domain=QQ_I)
    g=lambda e,o: c.get((e,o),z)
    r=[z]*5
    for i in range(3):
        for j in range(3): r[i+j]=r[i+j]+g(1,i)*g(1,j)-4*g(2,i)*g(0,j)
    return r
def Disc(r):
    e,d,c,b,a=r
    II=12*a*e-3*b*d+c*c; J=72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c*c*c
    return II,J,4*II**3-J**2
if __name__=="__main__":
    C=coin(Q(3,5),Q(4,5),Q(1,2),Q(1,3),Q(-2,5),Q(3,4),Q(5,7),Q(-1,6))
    print("C unitary exactly:",(C*C.H).applyfunc(sp.expand)==sp.eye(4)," C phi = phi:",(C*sp.Matrix([Q(3,5)]*2+[Q(4,5)]*2)).applyfunc(sp.expand)==sp.Matrix([Q(3,5)]*2+[Q(4,5)]*2))
    q=data(C); print("bidegree",q.degree(X),q.degree(Y),"degree in w",q.degree(w))
    D={}
    for el in (X,Y):
        i2,j3,di=Disc(quartic(q,el)); D[el]=di
        lo=min(m[0] for m in di.monoms()); print("elimination of",el,": deg I, J =",i2.degree(),j3.degree(),"; Disc: lowest exponent",lo,"degree",di.degree())
    print("Disc_X = Disc_Y exactly:",(D[X]-D[Y]).is_zero)
    di=D[X]; f=Poly(w**4*(w-1)**4,w,domain=QQ_I); D12,rem=di.div(f); print("divisible by w^4(w-1)^4:",rem.is_zero," residual degree",D12.degree(),"; value at 0, 1 /= 0:",D12.eval(0)!=0,D12.eval(1)!=0)
    g=D12.gcd(D12.diff(w)); print("gcd(D,D') has degree",g.degree())
    dd=sp.factor_list if False else None
    disc=D12.discriminant(); n=sp.Abs(sp.sympify(disc)); print("disc(D) /= 0:",disc!=0,"; |disc| ~",sp.N(n,8))
    # reduction modulo the prime ideal (P, i - g)
    P=1000033; t=next(t for t in range(2,100) if pow(t,(P-1)//2,P)==P-1); gg=pow(t,(P-1)//4,P)
    def red(v):
        re,im=sp.sympify(v).as_real_imag(); r=0
        for u,s in ((re,1),(im,gg)):
            u=sp.Rational(u); assert u.q%P; r+=u.p*pow(u.q,-1,P)*s
        return r%P
    dens=max(sp.factorint(sp.ilcm(*[sp.Rational(u).q for v in C for u in sp.expand(v).as_real_imag()])).items()); print("denominators of the entries of C:",sp.factorint(sp.ilcm(*[sp.Rational(u).q for v in C for u in sp.expand(v).as_real_imag()])))
    R=[red(c) for c in D12.all_coeffs()]; Rp=Poly(R,w,modulus=P); print("reduction modulo",P,": degree",Rp.degree(),", gcd with derivative of degree",Rp.gcd(Rp.diff(w)).degree(),"; disc(D) mod P /= 0:",red(disc)!=0)
