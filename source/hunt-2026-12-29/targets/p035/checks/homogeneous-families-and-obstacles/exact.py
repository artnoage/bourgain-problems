# Exact (sympy) checks for the audit AUDIT-HOMOGENEOUS-FAMILIES-AND-OBSTACLES. Identities only; no proofs of the theorems.
import sympy as sp, itertools, math
x1,x2,t=sp.symbols('x1 x2 t',real=True)
print("== 1. Proposition A, Step 1")
n11,n12,n22,om=[sp.Function(s)(x1,x2) for s in ("n11","n12","n22","om")]
M=sp.Matrix([[n22,-n12],[-n12,n11]])
dd=sum(sp.diff(M[i,j],[x1,x2][i],[x1,x2][j]) for i in range(2) for j in range(2))
sv=sp.diff(n11,x2,2)-2*sp.diff(n12,x1,x2)+sp.diff(n22,x1,2)
print("div div N^perp = Saint-Venant expression:",sp.simplify(dd-sv)==0)
a,b=sp.diff(n12,x1)-sp.diff(n11,x2),sp.diff(n22,x1)-sp.diff(n12,x2)
print("curl of (d1 n12-d2 n11, d1 n22-d2 n12) = the same expression:",sp.simplify(sp.diff(b,x1)-sp.diff(a,x2)-sv)==0)
r1=sp.diff(n12-om,x1)-sp.diff(n11,x2); r2=sp.diff(n22,x1)-sp.diff(n12+om,x2)
print("rows curl free iff grad omega = that field:",sp.simplify(r1-(a-sp.diff(om,x1)))==0,sp.simplify(r2-(b-sp.diff(om,x2)))==0)
u=[sp.Function("u1")(x1,x2),sp.Function("u2")(x1,x2)]; X=[x1,x2]
E=lambda i,j:(sp.diff(u[i],X[j])+sp.diff(u[j],X[i]))/2
print("d_i d_j u_k = d_i E_jk + d_j E_ik - d_k E_ij:",all(sp.simplify(sp.diff(u[k],X[i],X[j])-(sp.diff(E(j,k),X[i])+sp.diff(E(i,k),X[j])-sp.diff(E(i,j),X[k])))==0 for i in range(2) for j in range(2) for k in range(2)))
print("== 2. Proposition A, Step 2")
al,be,a1,a2=sp.symbols('al be a1 a2',real=True)
r=sp.Matrix([a1,a2]); nu=sp.Matrix([sp.cos(al),sp.sin(al)]); S=(r*nu.T+nu*r.T)/2
nrm=sum(S[i,j]**2 for i in range(2) for j in range(2))
print("|r.nu|^2 = (|r|^2+(r,nu)^2)/2:",sp.simplify(nrm-(a1**2+a2**2+(r.T*nu)[0]**2)/2)==0)
R,B=sp.symbols('R B',positive=True)
D=sp.sqrt(2)*B*sp.pi*R**2+B*R*2*sp.pi*R; Em=B*R*2*sp.pi*R/sp.sqrt(2)
print("disc rotating about its centre: ratio =",sp.simplify(D/Em)," = 1+sqrt2:",sp.simplify(D/Em-1-sp.sqrt(2))==0)
print("== 3. Remark (2) after Proposition A: jump across a side with the normal e1")
h,s=sp.symbols('h s'); f=[sp.Function("f1"),sp.Function("f2")]
def ser(g,dx,dy,order=2): # Taylor polynomial at 0 in h
    return sp.series(g(dx,dy),h,0,order).removeO()
c=sp.symbols('c0:12'); poly=[c[0]+c[1]*x1+c[2]*x2+c[3]*x1**2+c[4]*x1*x2+c[5]*x2**2, c[6]+c[7]*x1+c[8]*x2+c[9]*x1**2+c[10]*x1*x2+c[11]*x2**2]
W=lambda p,q:(lambda w:sp.Matrix([[0,-w],[w,0]]))(((sp.diff(poly[1],x1)-sp.diff(poly[0],x2))/2).subs({x1:p,x2:q}))
U=lambda p,q:sp.Matrix([g.subs({x1:p,x2:q}) for g in poly])
pt=sp.Matrix([h/2,s*h]) # point of the common side of the squares with the centres 0 and h e1
J=(U(h,0)+W(h,0)*(pt-sp.Matrix([h,0])))-(U(0,0)+W(0,0)*pt)
Ee=sp.Matrix([sp.diff(poly[0],x1),(sp.diff(poly[0],x2)+sp.diff(poly[1],x1))/2]).subs({x1:0,x2:0})
rem=sp.expand(J-h*Ee); print("jump - h E(u) e1 = O(h^2):",all(sp.expand(z).coeff(h,0)==0 and sp.expand(z).coeff(h,1)==0 for z in rem))
print("== 4. Corollary 11.3")
A,Bb,y1,y2=sp.symbols('A Bb y1 y2')
print("q+(a^2/4b)y1^2 = b(y2+(a/2b)y1)^2:",sp.simplify(A*y1*y2+Bb*y2**2+A**2/(4*Bb)*y1**2-Bb*(y2+A/(2*Bb)*y1)**2)==0)
print("== 5. Proposition 11.2: the sets Z and the symbol of Q, exact (Gaussian integers and quadratic irrationals)")
I=sp.I; forms=[(1,2),(2,-3),(1,I),(sp.sqrt(2),1),(2+2*I,-3-3*I),(1+I,2-I),(0,1)]
def prim(a,b): # primitive m with a m1+b m2=0, or None
    for m in itertools.product(range(-6,7),repeat=2):
        if m!=(0,0) and math.gcd(*m)==1 and (m[0]>0 or (m[0]==0 and m[1]>0)) and sp.simplify(a*m[0]+b*m[1])==0: return m
bad=0
for k in range(1,5):
    for F in itertools.combinations(forms,k):
        ms={prim(*f) for f in F}-{None}
        for n in itertools.product(range(-5,6),repeat=2):
            zero=any(sp.simplify(a*n[0]+b*n[1])==0 for a,b in F)
            q=1-(n==(0,0))-sum((n[0]*m[1]-n[1]*m[0]==0)-(n==(0,0)) for m in ms)
            bad+= (q!=(0 if zero else 1))
print("primitive vectors:",{str(f):prim(*f) for f in forms}); print("wrong symbols of Q:",bad)
print("== 6. Proposition B, numbers: increase >= 4(1-eps-eta)(L-R0), bound 8 R0 A; contradiction for L/R0 > 1+2A/(1-eps-eta)")
A_,L_,R_,d_=sp.symbols('A L R d',positive=True)
print(sp.solve(sp.Eq(4*(1-d_)*(L_-R_),8*R_*A_),L_))
