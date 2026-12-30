"""Audit of edges/RESULT.md: exact checks (sympy, rationals). Written independently of check_identities.py."""
import sympy as sp
from fractions import Fraction as Fr

ok = []
def chk(name, cond):
    ok.append((name, bool(cond)))
    print(("ok   " if cond else "FAIL ") + name)

E, l, c, k, th, t = sp.symbols('E lambda c kappa theta t')
def A(v, E=E, l=l): return sp.Matrix([[E - l*v, -1], [1, 0]])
Z = lambda M: sp.simplify(M) == sp.zeros(*M.shape)
Ap, Am = A(1), A(-1)
X = sp.Matrix([[0,1],[0,0]]); Y = sp.Matrix([[0,0],[1,0]]); H = sp.Matrix([[1,0],[0,-1]]); J = Y - X
S = sp.Matrix([[0,1],[1,0]]); D = sp.Matrix([[1,0],[0,-1]])
br = lambda P, Q: P*Q - Q*P

# Section 1
chk("(1.1) A_- A_+^-1 = 1 + 2 lambda X", Z(Am*Ap.inv() - (sp.eye(2) + 2*l*X)))
chk("(1.1) A_-^-1 A_+ = 1 + 2 lambda Y", Z(Am.inv()*Ap - (sp.eye(2) + 2*l*Y)))
chk("brackets", br(X,Y)==H and br(H,X)==2*X and br(Y,H)==2*Y)
chk("J e = e_perp", Z(J*sp.Matrix([sp.cos(th),sp.sin(th)]) - sp.Matrix([-sp.sin(th),sp.cos(th)])))

# (1.2)/(1.3): derive delta_M directly from the definition of rho, for a general trace-zero M and f = e^{i n theta}
a, b, d, n = sp.symbols('a b d n')
M = sp.Matrix([[a, b],[d, -a]])
e = sp.Matrix([sp.cos(th), sp.sin(th)]); ep = sp.Matrix([-sp.sin(th), sp.cos(th)])
ge = (sp.eye(2) - t*M)*e              # g^{-1}e up to O(t^2)
r = sp.sqrt((ge.T*ge)[0])
# angle displacement at first order: <g^{-1}e, e_perp>/|..|
dtau = sp.diff(sp.atan2((ge.T*ep)[0], (ge.T*e)[0]), t).subs(t, 0)
dfac = sp.diff(1/r, t).subs(t, 0)
xi = ((M*e).T*ep)[0]
chk("(1.3) first order of tau_{g^-1} is -xi_M", sp.simplify(dtau + xi) == 0)
chk("(1.3) xi_M' = -2<Me,e>", sp.simplify(sp.diff(xi, th) + 2*((M*e).T*e)[0]) == 0)
chk("(1.3) first order of |g^-1 e|^-1 is -xi_M'/2", sp.simplify(dfac + sp.diff(xi, th)/2) == 0)
# composition law of delta: delta is a Lie algebra homomorphism, [delta_M,delta_N]=delta_[M,N]
def delta(M, f):
    xi = ((M*e).T*ep)[0]
    return -xi*sp.diff(f, th) - sp.diff(xi, th)/2*f
f = sp.Function('f')(th)
for P, Q, nm in [(X,Y,'XY'),(H,X,'HX'),(Y,H,'YH')]:
    chk("delta homomorphism "+nm, sp.simplify(sp.expand_trig(sp.expand(delta(P,delta(Q,f))-delta(Q,delta(P,f))-delta(br(P,Q),f))))==0)
chk("delta_J = -d/dtheta", sp.simplify(delta(J, f) + sp.diff(f, th)) == 0)
# Fourier coefficients b_i(n): |b_i| <= |M|(|n|+1): coefficient of xi at +-2 times (i n + i*(+-2)/2)
fexp = sp.expand(sp.simplify(delta(M, sp.exp(sp.I*n*th)).rewrite(sp.exp)*sp.exp(-sp.I*n*th)))
xiexp = sp.expand(xi.rewrite(sp.exp))
z = sp.symbols('z')
fz = sp.expand(sp.powsimp(fexp.subs(th, sp.log(z)/sp.I), force=True)); fz = sp.simplify(fz)
xz = sp.simplify(sp.expand(xiexp.subs(th, sp.log(z)/sp.I)))
good = True
for i in (-2, 0, 2):
    ci = sp.simplify(sp.Poly(sp.expand(fz*z**2), z).coeff_monomial(z**(i+2)))
    xi_i = sp.simplify(sp.Poly(sp.expand(xz*z**2), z).coeff_monomial(z**(i+2)))
    good &= sp.simplify(ci + sp.I*(n + sp.Rational(i,2))*xi_i) == 0
chk("b_i(n) = -i (n+i/2) xi_i", good)

# Section 2
g = sp.Matrix([[1,-c],[0,k]])/sp.sqrt(k)
for v in (1,-1):
    G = sp.simplify(g*A(v, 2*c)*g.inv())
    chk(f"(2.1) v={v}", Z(G - sp.Matrix([[c-l*v,(c**2-1-l*v*c)/k],[k,c]])))
    R = sp.Matrix([[c,-k],[k,c]])
    diff = G - R + l*v*sp.Matrix([[1,c/k],[0,0]])
    chk(f"case 1, v={v}", sp.simplify(diff.subs(c, sp.sqrt(1-k**2))) == sp.zeros(2))
    chk(f"E<0 symmetry v={v}", Z(A(v) + D*A(-v, -E)*D))
    chk(f"A^-1 = SAS v={v}", Z(A(v).inv() - S*A(v)*S)); chk(f"A^t = DAD v={v}", Z(A(v).T - D*A(v)*D))
chk("det g = 1", sp.simplify(g.det()-1)==0)

# unipotents in the conjugated picture (E-independence is used only for u,v themselves)
At = {v: g*A(v,2*c)*g.inv() for v in (1,-1)}
chk("At_-^-1 At_+ = g v g^-1", Z(At[-1].inv()*At[1] - g*(sp.eye(2)+2*l*Y)*g.inv()))
chk("At_+ At_-^-1 = g u^-1 g^-1", Z(At[1]*At[-1].inv() - g*(sp.eye(2)-2*l*X)*g.inv()))
chk("(At_+ g)^-1 = A_+^-1 g^-1", Z((At[1]*g).inv() - A(1,2*c).inv()*g.inv()))

# exact two-step identity: gamma = b2 ... ; the law of A_{w'}A_w A_v^-1 A_v'^-1
from itertools import product
cnt = {}
u_ = sp.eye(2)+2*l*X
targets = {'1':sp.eye(2),'u':u_,'u^-1':u_.inv(),'A+uA+^-1':Ap*u_*Ap.inv(),'A+u^-1A+^-1':Ap*u_.inv()*Ap.inv()}
rest = 0
for v1,w1,v2,w2 in product((1,-1),repeat=4):
    gam = sp.expand(A(w2)*A(w1)*A(v1).inv()*A(v2).inv())
    for nm,Tm in targets.items():
        if Z(sp.expand(gam-Tm)): cnt[nm]=cnt.get(nm,0)+1; break
    else: rest += 1
print("   law of A_w'A_wA_v^-1A_v'^-1 (out of 16):", cnt, "others:", rest)

# rational constants
chk("36*144=5184, 2*5184=10368, 2*10368=20736", 36*144==5184 and 2*5184==10368 and 2*10368==20736)
c3, c2 = Fr(1,70), Fr(1,120)
chk("c3(1-35c3)=1/140", c3*(1-35*c3)==Fr(1,140)); chk("12 c2 c3 = 1/700", 12*c2*c3==Fr(1,700))
chk("1/140-1/700>1/280", Fr(1,140)-Fr(1,700)>Fr(1,280))
chk("(4N+3)(4N+1)<=35N^2, N>=1", all((4*N+3)*(4*N+1)<=35*N*N for N in range(1,2000)) and 16*1+16*1+3==35)
chk("(6/8)(1+2/30)^3<0.92", Fr(6,8)*(1+Fr(2,30))**3 < Fr(92,100))
chk("20(1/195-1/4)+1 < -3", 20*(Fr(1,195)-Fr(1,4))+1 < -3)
chk("130/4>=32 and 1/32>1/100, 1/4+5/100=3/10<1/3", Fr(130,4)>=32 and Fr(1,4)+Fr(5,100)==Fr(3,10) and Fr(3,10)<Fr(1,3))
chk("1/3-3/10=1/30>1/100", Fr(1,3)-Fr(3,10)==Fr(1,30) and Fr(1,30)>Fr(1,100))
chk("7tau/4<=7/8 for tau<=1/2", Fr(7,4)*Fr(1,2)==Fr(7,8))
chk("36*900=32400, 2*32400*3*2... rate", 36*900==32400 and Fr(1,32400)*Fr(1,2)*Fr(1,3)==2*Fr(1,388800))
# length recursion
L = {1:1}
import functools
@functools.lru_cache(None)
def ell(k):
    if k==1: return 1
    if k%2==0: i,j=(k//2,k//2) if k%4==2 else (k//2-1,k//2+1)
    else: i,j=(k-1)//2,(k+1)//2
    return 2*(ell(i)+ell(j))
@functools.lru_cache(None)
def ck(k):
    if k==1: return 1
    if k%2==0: i,j=(k//2,k//2) if k%4==2 else (k//2-1,k//2+1); return ck(i)*ck(j)
    i,j=(k-1)//2,(k+1)//2; return 2*ck(i)*ck(j)
chk("l_k<=10(k-2)^2, 3<=k<=20000", all(ell(k)<=10*(k-2)**2 for k in range(3,20001)))
chk("l_k<=10k^2", all(ell(k)<=10*k*k for k in range(1,20001)))
chk("1<=c_k<=2^(k-1), k<=3000", all(1<=ck(k)<=2**(k-1) for k in range(1,3001)))
print("max l_k/k^2 =", max((ell(k)/k**2,k) for k in range(1,20001)))
chk("parities of i,j as claimed", all((k%4==2 and (k//2)%2==1) or (k%4==0 and (k//2-1)%2==1) for k in range(2,1000,2)))
print("FAILED:", [n for n,v in ok if not v])
