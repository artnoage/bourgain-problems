"""High precision tests (mpmath, 80 digits) with random free words in Isom(H^5), i.e. Moebius maps of R^4:
   gamma(x)=p+lam*O*J(x-q).  Tests: composition; (3.9) for k=3 blocks; (1.2),(4.2),(4.3);
   the factorisation of |(g^{-1})'(y)| in 7.3; the expansion of |y'-m(x)|^{-2s} in 7.3."""
import random
from mpmath import mp, mpf, matrix, eye, sqrt, mpc, exp, log, norm, qr
mp.dps = 80
random.seed(20261231)
d = 4
def vec(): return matrix([mpf(random.uniform(-1,1)) for _ in range(d)])
def dot(a,b): return sum(a[i]*b[i] for i in range(len(a)))
def n2(a): return dot(a,a)
def J(v): return v/n2(v)
def R(v): return eye(d)-2*(v*v.T)/n2(v)
def rot():
    A = matrix(d,d)
    for i in range(d):
        for j in range(d): A[i,j]=mpf(random.gauss(0,1))
    Q,_ = qr(A); return Q
def opn(A):  # Frobenius norm is enough (equivalent)
    return sqrt(sum(A[i,j]**2 for i in range(A.rows) for j in range(A.cols)))
class M:
    def __init__(s,p,q,l,O): s.p,s.q,s.l,s.O=p,q,l,O
    def __call__(s,x): return s.p+s.l*(s.O*J(x-s.q))
    def inv(s): return M(s.q,s.p,s.l,s.O.T)
    def der(s,x): return s.l/n2(x-s.q)          # |g'(x)|
    def o(s,x): return s.O*R(x-s.q)             # orthogonal part of g'(x)
def mul(a,b):
    v=b.p-a.q
    return M(a(b.p), b.inv()(a.q), a.l*b.l/n2(v), a.O*R(v)*b.O)
def prod(ws):
    g=ws[0]
    for h in ws[1:]: g=mul(g,h)
    return g
# generators: 5 free letters with separated p_a,q_a (and det O = +-1)
def gens(m=5,lam=mpf('1e-3')):
    while True:
        pts=[vec() for _ in range(2*m)]
        if min(sqrt(n2(pts[i]-pts[j])) for i in range(2*m) for j in range(i)) > 0.45: break
    L=[]
    for a in range(m):
        g=M(pts[2*a],pts[2*a+1],lam*mpf(random.uniform(0.3,1)),rot()); L+= [g,g.inv()]
    return L
def word(L,k,first=None,prev=None):
    w=[]; 
    while len(w)<k:
        i=random.randrange(len(L))
        if (w and i==(w[-1]^1)) or (not w and prev is not None and i==(prev^1)): continue
        w.append(i)
    return w
mx={}
def rec(k,v): mx[k]=max(mx.get(k,mpf(0)),abs(v))
for trial in range(60):
    L=gens()
    # composition formula against direct evaluation
    w=word(L,7); g=prod([L[i] for i in w]); x=vec(); z=x
    for i in reversed(w): z=L[i](z)
    rec('composition', sqrt(n2(g(x)-z))/g.l)
    # (3.9): m = a0 b1 a1 b2 a2 b3 a3, all parts 3 letters
    parts=[];prev=None
    for _ in range(7):
        u=word(L,3,prev=prev); prev=u[-1]; parts.append(prod([L[i] for i in u]))
    a=parts[0::2]; b=parts[1::2]; m=prod(parts)
    tau=max([h.l for h in parts])
    sig=mpf(1)
    for h in a: sig*=h.l
    sig*=tau**3
    X=eye(d)
    for h in range(3):
        y,xx=a[h].q,a[h+1].p
        Z=(b[h].l/tau)/n2(b[h].p-y)/n2(b[h].q-xx)*(R(b[h].p-y)*b[h].O*R(b[h].q-xx))
        X=X*(a[h].O*Z)
    main=X*a[3].O
    nrm=opn(main)
    rec('(3.9) relative error / tau', opn(m.l*m.O/sig-main)/nrm/tau)
    rec('(3.9) |p_m-p_a0|/lam_a0', sqrt(n2(m.p-a[0].p))/a[0].l)
    rec('(3.9) |q_m-q_ak|/lam_ak', sqrt(n2(m.q-a[3].q))/a[3].l)
    # a path (y; l,m,R): orbit points
    lw=word(L,4); mw=word(L,6,prev=lw[-1]); Rw=word(L,8,prev=mw[-1])
    allw=lw+mw+Rw
    y=L[random.choice([i for i in range(len(L)) if i!=allw[0]])].p + mpf('1e-3')*vec()
    ys=[y]
    for i in allw: ys.append(L[i].inv()(ys[-1]))
    pR=prod([L[i] for i in Rw]).p
    xs=[None]*(len(allw)+1)
    # x_i = p_{e_{i+1}...e_n}
    cur=L[allw[-1]].p; xs[len(allw)-1]=cur
    for i in range(len(allw)-2,-1,-1):
        cur=L[allw[i]](cur); xs[i]=cur
    # (4.1),(4.2),(4.3) for a random line
    n=len(allw); i1=len(lw); i2=i1+len(mw)
    U=vec(); U=U/sqrt(n2(U))
    Ui={i2:U}
    for i in range(i2-1,i1-1,-1): Ui[i]=L[allw[i]].o(ys[i+1])*Ui[i+1]
    Ux={i:R(xs[i]-ys[i])*Ui[i] for i in Ui}
    for i in range(i1,i2):
        rec('(4.2) U^x', opn(L[allw[i]].o(xs[i+1])*Ux[i+1]-Ux[i]))
    G=prod([L[i] for i in mw])
    dd=lambda u,v: sqrt(abs(1-dot(u,v)**2))
    rec('(4.3) d(U_i^x,O_g U_i\')/lam_g', dd(Ux[i1],G.O*Ui[i2])/G.l)
    # factorisation of |(g^{-1})'(y)|
    gl=prod([L[i] for i in lw]); gR=prod([L[i] for i in Rw]); gg=prod([L[i] for i in allw])
    y1=gl.inv()(y)
    lhs=gg.inv().der(y); rhs=gl.inv().der(y)*gR.l*G.der(gR.p)/n2(y1-G(gR.p))
    rec("7.3 |(g^-1)'(y)|", lhs/rhs-1)
    # expansion of the power -2s
    lam=G.l; T=mpf(1e3)/lam; s=mpc(random.uniform(0.5,2),T)
    for _ in range(3):
        x=gR.p+mpf('1e-2')*vec()
        E=dot(J(y1-G.p),G.O*J(x-G.q))
        q=exp(-s*(log(n2(y1-G(x)))-log(n2(y1-G.p))))
        rec('7.3 phase: |ratio-e^{2iT lam E}|/(lam+T lam^2)', abs(q-exp(mpc(0,2*T*lam*E)))/(lam+T*lam**2))
        x2=x+mpf('1e-9')*vec()
        E2=dot(J(y1-G.p),G.O*J(x2-G.q))
        rec('7.3 |E(x)-E(x2)|/|x-x2|', abs(E-E2)/sqrt(n2(x-x2)))
for k,v in mx.items(): print("%-52s max = %s"%(k,mp.nstr(v,5)))
