"""Exact check (Gaussian integers / Z[sqrt2]) of the commutation relations of RESULT.md Section 7 for the finite-time operators R_N,
and of the closed form for C_0^3. Amplitudes are propagated exactly: coin = (integer matrix)/den."""
import sympy as sp
from fractions import Fraction as F
import math
def prop(Cnum,steps,N):
    """Cnum: d x d matrix of Gaussian integers (pairs handled as python complex ints via tuples); returns list of a_n numerators"""
    d=len(steps); out=[]
    st=[{ (0,0,j):(1,0)} for j in range(d)]
    for n in range(1,N+1):
        an=[[None]*d for _ in range(d)]; new=[]
        for col in range(d):
            nx={}
            for (x,y,j),(a,b) in st[col].items():
                for i in range(d):
                    c,e=Cnum[i][j]
                    if c==0 and e==0: continue
                    key=(x+steps[i][0],y+steps[i][1],i); p,q=nx.get(key,(0,0)); nx[key]=(p+a*c-b*e,q+a*e+b*c)
            for i in range(d): an[i][col]=nx.pop((0,0,i),(0,0))
            new.append(nx)
        st=new; out.append(an)
    return out
def Rn(an,den2):
    d=len(an[0]); R=[[(F(0),F(0)) for _ in range(d)] for _ in range(d)]
    for n,a in enumerate(an,1):
        s=F(1,den2**n)
        for i in range(d):
            for j in range(d):
                re=sum(a[k][i][0]*a[k][j][0]+a[k][i][1]*a[k][j][1] for k in range(d)); im=sum(a[k][i][0]*a[k][j][1]-a[k][i][1]*a[k][j][0] for k in range(d))
                R[i][j]=(R[i][j][0]+s*re,R[i][j][1]+s*im)
    return R
def S(R): return sp.Matrix(len(R),len(R),lambda i,j:sp.Rational(R[i][j][0].numerator,R[i][j][0].denominator)+sp.I*sp.Rational(R[i][j][1].numerator,R[i][j][1].denominator))
def zero(M): return all(sp.expand(e)==0 for e in M)
I=sp.I
sq=[(1,0),(0,1),(-1,0),(0,-1)]            # E,N,W,S as in the source
ip={0:(1,0),1:(0,1),2:(-1,0),3:(0,-1)}
CF=[[ip[(j*k)%4] for k in range(4)] for j in range(4)]
R=S(Rn(prop(CF,sq,16),4))
W0=sp.zeros(4,4)
for j in range(4): W0[(j+1)%4,j]=sp.expand(I**(-(j+1)))
Rf=sp.zeros(4,4)
for j in range(4): Rf[(-j)%4,j]=1
print("Fourier square: [R_16,W0]=0:",zero(R*W0-W0*R)," [R_16,I]=0:",zero(R*Rf-Rf*R)," I W0 I=-i W0^-1:",zero(Rf*W0*Rf+I*W0.inv()))
lam=sp.symbols('lam'); cp=sp.factor((R-lam*sp.eye(4)).det()); print("  char. polynomial factors (degree,multiplicity):",[(sp.degree(p,lam),m) for p,m in sp.factor_list(sp.expand((R-lam*sp.eye(4)).det()),lam)[1]])
print("  eigenvalues of R_16:",sorted(float(sp.re(v)) for v in sp.Poly(sp.expand((R-lam*sp.eye(4)).det()),lam).nroots(n=20,maxsteps=200)))
CG=[[(-1,0) if i==j else (1,0) for j in range(4)] for i in range(4)]
R=S(Rn(prop(CG,sq,16),4)); print("Grover square: eigenvalues of R_16 with multiplicity:",{float(k):v for k,v in R.eigenvals().items()})
tr=[(-1,-1),(1,0),(0,1)]
CG3=[[(-1,0) if i==j else (2,0) for j in range(3)] for i in range(3)]
R=S(Rn(prop(CG3,tr,18),9)); print("Grover triangle: eigenvalues of R_18 with multiplicity:",{float(k):v for k,v in R.eigenvals().items()})
# C_0^3: exact recursion of the generating functions, against propagation; entries in Z[sqrt2]: use sqrt2*C = [[0,0,sqrt2],[1,1,0],[1,-1,0]], conjugated so that amplitudes are rational
# diag(1,1,1) rescaling e2 -> sqrt2 e2 is not unitary, so propagate in floating point and compare with 2/pi, 8/pi-2
import numpy as np
C0=np.array([[0,0,math.sqrt(2)],[1,1,0],[1,-1,0]])/math.sqrt(2); N=300; L=N+2
psi=np.zeros((3,3,2*L+1,2*L+1)); 
for j in range(3): psi[j,j,L,L]=1
RR=np.zeros((3,3))
for n in range(N):
    t=np.einsum('ij,cjxy->cixy',C0,psi)
    for i,(a,b) in enumerate(tr): t[:,i]=np.roll(t[:,i],(a,b),axis=(1,2))
    A=t[:,:,L,L].T.copy(); RR+=A.T@A; t[:,:,L,L]=0; psi=t
print("C_0^3: R_300 =",np.round(RR,6).tolist()," 2/pi =",round(2/math.pi,6)," 8/pi-2 =",round(8/math.pi-2,6))
