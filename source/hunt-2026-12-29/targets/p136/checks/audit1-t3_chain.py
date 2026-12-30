# exact tests of 4.1 and Lemma 4.1
import sympy as sp, math, itertools
from fractions import Fraction as F
x=sp.symbols('x')
def coeffs(p,n):
    P=sp.Poly(sp.expand(p),x); c=[0]*n
    for (i,),v in P.terms(): c[i]=int(v)
    return c
for B in (2,3,5):
  for m in (4,5,6):
    n=5*m+5
    ks=[coeffs(x**i*(x-1)**3*(B*x**5-1),n) for i in range(5*m-3)]
    Y=[coeffs(x**(5*m+a-1)*(x-1)**3,n) for a in (1,2)]
    kP=[-1,3,-3,1]
    freq=[2*i+2 for i in range(n)]
    for k in ks+Y:
        assert sum(k)==0 and sum(k[i]*freq[i] for i in range(n))==0 and sum(k[i]*freq[i]**2 for i in range(n))==0
    pf=[1,3,5,7]
    assert sum(kP)==0 and sum(a*b for a,b in zip(kP,pf))==0 and sum(a*b*b for a,b in zip(kP,pf))==0
    assert all(sum(map(abs,k))==8*(B+1) for k in ks) and all(sum(map(abs,k))==8 for k in Y) and sum(a*a for a in kP)==20
    K=sp.Matrix(ks)
    assert K.rank()==5*m-3
    y1=[-1,3,-3,1,0]; y2=[0,-1,3,-3,1]
    E=lambda y:[sp.Rational(1,B**(i//5))*y[i%5] for i in range(n)]
    U=sp.Matrix([E(y1),E(y2)])
    assert (K*U.T).is_zero_matrix
    Tm=sp.Matrix([E([1]*5),E([0,1,2,3,4]),E([0,1,4,9,16])])
    Qs=sp.Matrix([[1]*n,list(range(n)),[i*i for i in range(n)]])
    VU=sp.Matrix(ks+U.tolist())
    comp=sp.Matrix(Qs.tolist()+Tm.tolist())
    assert (VU*comp.T).is_zero_matrix and VU.rank()==5*m-1 and comp.rank()==6
    for y in Y:
        assert sp.Matrix(VU.tolist()+[y]).rank()==5*m-1
    # Y_a.E_y = kappa y^(a).y
    kap=sp.Rational(1,B**m)
    ys=sp.symbols('y0:5')
    Ey=[sp.Rational(1,B**(i//5))*ys[i%5] for i in range(n)]
    for a,yy in enumerate((y1,y2)):
        assert sp.expand(sum(Y[a][i]*Ey[i] for i in range(n))-kap*sum(yy[c]*ys[c] for c in range(5)))==0
    G=K*K.T
    import mpmath as mp
    mp.mp.dps=60
    ev=mp.eigsy(mp.matrix(G.tolist()),eigvals_only=True)
    lo=min(ev); hi=max(ev)
    assert hi<=64*(B+1)**2
    assert lo>=mp.mpf(B)**(-46*m)
    print(B,m,'rank ok; Gram eigenvalues min=%s max=%s; kappa^46=%s'%(mp.nstr(lo,5),mp.nstr(hi,6),mp.nstr(mp.mpf(B)**(-46*m),3)), 'log(8(B+1))/logB=%.3f'%(math.log(8*(B+1))/math.log(B)))
print('det Gram y1,y2 eig', sp.Matrix([[20,-15],[-15,20]]).eigenvals())
# switch frequencies distinct
S={}
for B in range(2,40):
    for i in range(B,60):
        s=2**i+2*B+1
        assert s not in S and s>=9 and s%2==1, (B,i,S.get(s))
        S[s]=(B,i)
print('switch frequencies distinct on the tested range, min',min(S))
# projection of (0,1,0,0,0)
c=sp.Matrix([[1]*5,[0,1,2,3,4],[0,1,4,9,16]])
P=sp.eye(5)-c.T*(c*c.T).inv()*c
print('y*_1=|y*|^2=',P[1,1], ' check |y*|^2=',(P[:,1].T*P[:,1])[0], ' y1 min',float(sp.sqrt(sp.Rational(22,35)*sp.Rational(3,4))), 'all diag',[P[i,i] for i in range(5)])
print('A_a range',(15/16)**8,(17/16)**8)
