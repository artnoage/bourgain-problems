# Own derivation of the table in 8.4: for each monomial m1^-p1 m2^-p2 l1^-q1 l2^-q2 (total degree 2..4)
#   delta(L) = (1/2pi) int_0^1 P(monomial) dxi  at l=m=(L+log xi, L+log(1-xi)),   P(L+2 pi i)-P(L)=delta(L)
import sympy as sp, itertools
w,x,y=sp.symbols('w x y')   # w=1/L, x=log xi, y=log(1-xi)
I=sp.I; pi=sp.pi
mom={(0,0):1,(1,0):-1,(0,1):-1,(2,0):2,(0,2):2,(1,1):2-pi**2/6}
def expand_factor(p,lam,N):
    """(L+lam)^(-p) = w^p (1+lam w)^(-p), series in w up to w^(p+N)"""
    return [sp.binomial(-p,k)*lam**k for k in range(N+1)]      # coefficient of w^(p+k)
def mul(a,b,N): return [sp.expand(sum(a[i]*b[k-i] for i in range(k+1))) for k in range(N+1)]
def series(p,sh,N):
    p1,p2,q1,q2=p; A,B,a,b=sh
    lam=[x+2*pi*I*a, y-pi*I+2*pi*I*b, x+2*pi*I*A, y+pi*I+2*pi*I*B]
    r=[sp.Integer(1)]+[sp.Integer(0)]*N
    for e,l in zip((p1,p2,q1,q2),lam):
        if e: r=mul(r,expand_factor(e,l,N),N)
    return r      # coefficients of w^(deg+k)
WORDS=[((1,1,1,1),1),((0,0,0,0),-1),((0,0,0,1),1),((1,0,1,1),-1),((1,0,0,0),1),((1,1,0,1),-1)]
def moment(e):
    P=sp.Poly(e,x,y); s=0
    for (i,j),c in P.terms(): s+=c*mom[(i,j)]
    return sp.expand(s)
def delta_coeffs(p,nmax):
    deg=sum(p); N=nmax-deg
    tot=[0]*(N+1)
    for sh,c in WORDS:
        s=series(p,sh,N)
        for k in range(N+1): tot[k]+=c*s[k]
    out={}
    for k in range(N+1):
        e=sp.expand(tot[k])
        P=sp.Poly(e,x,y)
        assert P.total_degree()<=2 or e==0
        out[deg+k]=sp.expand(moment(e)/(2*pi))
    return out
def solve(d,nmax):
    """P=sum_{n>=1} f_n L^-n ; P(L+2 pi i)-P(L) = delta ; returns f_3,f_4,f_5 (and f_1,f_2)"""
    f={}; h=2*pi*I
    # (L+h)^-n - L^-n = sum_{k>=1} binom(-n,k) h^k L^{-n-k}
    for n in range(1,nmax):
        # coefficient of L^{-(n+1)} : sum_{j<=n} f_j binom(-j, n+1-j) h^{n+1-j}
        s=sum(f[j]*sp.binomial(-j,n+1-j)*h**(n+1-j) for j in f)
        f[n]=sp.nsimplify(sp.expand((d.get(n+1,0)-s)/(sp.binomial(-n,1)*h)))
        f[n]=sp.expand(sp.simplify(f[n]))
    return f
table={3:{(0,1,1,0):I/3},
 4:{(0,1,1,0):-pi/2+I,(0,1,1,1):I/4,(0,1,2,0):I/2,(0,2,1,0):I/2,(1,1,1,0):I/4},
 5:{(0,1,1,0):-2*pi-7*I*pi**2/15+4*I,(0,1,1,1):-2*pi/5+I,(0,1,2,0):-4*pi/5+2*I,(0,2,1,0):-6*pi/5+2*I,(1,1,1,0):-3*pi/5+I,(0,1,1,2):I/5,(0,1,2,1):2*I/5,(0,1,3,0):3*I/5,
    (0,2,1,1):2*I/5,(0,2,2,0):4*I/5,(0,3,1,0):3*I/5,(1,1,2,0):2*I/5,(1,2,1,0):2*I/5,(2,1,1,0):I/5}}
def tab(n,p):
    if p in table[n]: return table[n][p]
    q=(p[2],p[3],p[0],p[1])
    if q in table[n]: return sp.conjugate(table[n][q])
    return sp.Integer(0)
bad=0; cnt=0
for deg in (2,3,4):
    for p in itertools.product(range(4),repeat=4):
        if sum(p)!=deg or p[0]+p[1]==0 or p[2]+p[3]==0: continue
        f=solve(delta_coeffs(p,6),6)
        assert sp.simplify(f[1])==0 and sp.simplify(f[2])==0
        for n in (3,4,5):
            cnt+=1
            diff=sp.simplify(sp.expand_complex(f[n]-tab(n,p)))
            if diff!=0:
                bad+=1; print('MISMATCH',p,'Phi_%d'%n,'mine',f[n],'table',tab(n,p))
    print('degree',deg,'done')
print('entries compared:',cnt,' mismatches:',bad)
