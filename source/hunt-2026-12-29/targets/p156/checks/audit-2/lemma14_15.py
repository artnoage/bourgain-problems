import sympy as sp, random
s,w=sp.symbols('s w')
# (1) recursion for U_r (Lemma 14) against implicit differentiation
random.seed(1)
def randpoly(D):
    return sum(random.randint(-3,3)*s**i*w**j for i in range(D+1) for j in range(D+1-i))
for D in (2,3):
    for trial in range(3):
        P=randpoly(D)
        Pw=sp.diff(P,w); Ps=sp.diff(P,s)
        if sp.degree(P,w)<1 or Pw==0: continue
        W=Pw
        U=[-Ps]
        for r in range(1,4):
            Ur=U[-1]
            U.append(sp.expand(W*(W*sp.diff(Ur,s)-Ps*sp.diff(Ur,w))-(2*r-1)*Ur*(W*sp.diff(W,s)-Ps*sp.diff(W,w))))
        # direct: total derivative operator d/ds = ∂s - (Ps/Pw) ∂w
        def Dt(F): return sp.together(sp.diff(F,s)-Ps/Pw*sp.diff(F,w))
        F=-Ps/Pw
        for r in range(1,5):
            diff=sp.simplify(sp.together(F-U[r-1]/W**(2*r-1)))
            assert diff==0,(D,r)
            assert sp.Poly(U[r-1],s,w).total_degree()<=(2*r-1)*D
            F=Dt(F)
print("Lemma 14 recursion ok")
# (2) Lemma 15: scaling exponent of the determinant
from mpmath import mp, mpf, matrix, det, sin, cos, exp, log
mp.dps=120
def e(g,n0):
    if g==1: return n0*(n0-1)//2
    k=0;tot=0;left=n0
    while left>0:
        t=min(left,k+1); tot+=t*k; left-=t; k+=1
    return tot
random.seed(3)
for g,n0 in ((1,3),(1,5),(2,3),(2,4),(2,6),(2,8)):
    cf=[[mpf(random.uniform(-2,2)) for _ in range(3)] for _ in range(n0)]
    ph=lambda i,p: sin(cf[i][0]*p[0]+cf[i][1]*(p[1] if g==2 else 0)+cf[i][2])*exp(cf[i][1]*p[0]*mpf('0.7')+(cf[i][0]*p[1]*mpf('0.3') if g==2 else 0))
    pts=[[mpf(random.random()) for _ in range(g)] for _ in range(n0)]
    vals=[]
    for k in (3,4):
        rho=mpf(10)**(-k)
        M=matrix(n0,n0)
        for i in range(n0):
            for j in range(n0):
                M[i,j]=ph(i,[rho*t for t in pts[j]])
        vals.append(abs(det(M)))
    print("g",g,"n0",n0,"measured exponent",mp.nstr(log(vals[0]/vals[1],10),8),"e_g",e(g,n0))
