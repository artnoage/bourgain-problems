# (6.3), Lemma 4(a),(b), (7.5), (7.7) with own code. mpmath 60 digits.
import random, sys
from mpmath import mp, mpf, matrix, sqrt, log
import mpmath as m
exec(open('check_c.py').read().split("bad=0")[0])   # class Mob, R, J, randO ...
random.seed(7)
def lam_of(words): 
    g=words[0]
    for w in words[1:]: g=g*w
    return g
def sep(u,v,c): return nrm(u-v)>=c
def randword(L,lam,c=mpf('.35'),prev=None):
    out=[]
    for _ in range(L):
        while True:
            g=randM(3,lam*mpf(random.uniform(.5,2)))
            if prev is None or sep(g.p,prev.q,c):
                break
        out.append(g); prev=g
    return out
def opn(M): # operator norm via largest eigenvalue of M^T M
    E,_=m.eigsy(M.T*M); return sqrt(max(E))
# --- (6.3): lambda_m O_m = sigma_A ( X_1...X_k O_{a_k} + O(tau) )
print("(6.3): error / (tau*norm of the product)")
k=3
for lt in (3,5,7):
    tau=mpf(10)**(-lt)
    worst=0
    for rep in range(6):
        a=[None]*(k+1); b=[None]*(k+1)
        w=randword(2*k+1,tau)         # a0 b1 a1 ... bk ak, each a block of size about tau
        a=[w[2*h] for h in range(k+1)]; b=[None]+[w[2*h-1] for h in range(1,k+1)]
        g=lam_of(w)
        X=[]
        for h in range(1,k+1):
            y=a[h-1].q; x=a[h].p; bb=b[h]
            Z=(bb.l/tau)/dot(bb.p-y,bb.p-y)/dot(bb.q-x,bb.q-x)*(R(bb.p-y)*bb.O*R(bb.q-x))
            X.append(a[h-1].O*Z)
        sig=tau**k
        for h in range(k+1): sig*=a[h].l
        Pm=X[0]
        for h in range(1,k): Pm=Pm*X[h]
        Pm=Pm*a[k].O
        err=opn(g.l*g.O*(1/sig)-Pm)
        worst=max(worst,err/(tau*opn(Pm)))
    print("   tau=1e-%d:"%lt, m.nstr(worst,5))
# --- R^5 model
def vv(x): return matrix([x[0],x[1],x[2],dot(x,x),1])
def D(x,h): return matrix([h[0],h[1],h[2],2*dot(x,h),0])
def BB(a,b): return a[3]*b[4]+a[4]*b[3]-2*(a[0]*b[0]+a[1]*b[1]+a[2]*b[2])
def tilde(g):
    # linear map with tilde g v(x)=|g'(x)|^{-1} v(gx); determined by 5 points
    pts=[rv(3) for _ in range(5)]
    A=matrix(5,5); B=matrix(5,5)
    for j,x in enumerate(pts):
        a=vv(x); b=vv(g(x))/g.jac(x)
        for i in range(5): A[i,j]=a[i]; B[i,j]=b[i]
    return B*m.inverse(A)
def onb(vecs):
    Q=[]
    for v in vecs:
        for _ in range(2):
            for q in Q: v=v-dot(q,v)*q
        Q.append(v/nrm(v))
    return Q
def proj(Q):
    P=matrix(5,5)
    for q in Q:
        for i in range(5):
            for j in range(5): P[i,j]+=q[i]*q[j]
    return P
def dist(Q1,Q2): return opn(proj(Q1)-proj(Q2))
def direc(Q,x):
    # kernel of B(v(x),.) in span Q, reduced mod v(x): unit vector e in R^3 with F(x,Re)=kernel
    c=[BB(vv(x),q) for q in Q]
    # two kernel vectors
    i0=max(range(3),key=lambda i:abs(c[i]))
    ks=[Q[i]-(c[i]/c[i0])*Q[i0] for i in range(3) if i!=i0]
    # combination with last coordinate 0
    a,b=ks[0][4],ks[1][4]
    u=b*ks[0]-a*ks[1]
    h=matrix([u[0],u[1],u[2]])
    if nrm(h)<mpf(10)**(-40): raise RuntimeError
    return h/nrm(h)
def pm(e,f): return min(nrm(e-f),nrm(e+f))
g=randM(3,1e-3); t=tilde(g); x=rv(3); e=randO(3)[:,0]; y=rv(3)
L=onb([vv(y),D(y,e),vv(x)])
print("Lemma 4(a): dir(L,x)=R_{x-y}e:", m.nstr(pm(direc(L,x),R(x-y)*e),3))
tL=onb([t*q for q in L])
print("Lemma 4(a): dir(g~L,gx)=O R_{x-q} dir(L,x):", m.nstr(pm(direc(tL,g(x)),g.O*R(x-g.q)*direc(L,x)),3))
# --- (7.5): long chain, letters of size r, noise w1 in Gr(3,5) at each step
print("(7.5): |dir - O_m dir| / w1 for a chain of N letters of size r=1e-3")
def perturb(Q,x,y,w):
    # subspace at distance about w, which still contains v(x) and v(y) up to w
    return onb([q+w*matrix([mpf(random.gauss(0,1)) for _ in range(5)]) for q in Q])
for N in (5,20,60):
    w1=mpf(10)**(-9)
    word=randword(N,mpf('1e-3'))
    y0=rv(3)
    while not sep(y0,word[0].p,mpf('.35')): y0=rv(3)
    # backward points Y_i
    Y=[y0]
    for e_ in word: Y.append(e_.inv()(Y[-1]))
    xs=[None]*(N+1)
    xx=rv(3)
    while not sep(xx,word[-1].q,mpf('.35')): xx=rv(3)
    xs[N]=xx
    for i in range(N-1,-1,-1): xs[i]=word[i](xs[i+1])
    e0=randO(3)[:,0]
    Lc=onb([vv(xs[N]),D(xs[N],e0),vv(Y[N])])
    dirs=[None]*(N+1); 
    LN=Lc
    dirs[N]=direc(Lc,xs[N])
    for i in range(N-1,-1,-1):
        tl=onb([tilde(word[i])*q for q in Lc])
        # new heavy space: near tl (distance ~w1) ; then rectified so that it contains v(x^i), v(Y_i)  (L_i^o)
        Lp=perturb(tl,xs[i],Y[i],w1/3)
        # L^o = span(v(x^i), v(Y_i), f), f in Lp orthogonal to projections
        P=proj(Lp); lx=P*vv(xs[i]); ly=P*vv(Y[i])
        f=None
        for q in Lp:
            c=onb([lx,ly]); u=q
            for z in c: u=u-dot(z,u)*z
            if f is None or nrm(u)>nrm(f): f=u
        Lc=onb([vv(xs[i]),vv(Y[i]),f/nrm(f)])
        dirs[i]=direc(Lc,xs[i])
        # step error
    gm=lam_of(word)
    pred=gm.O*R(xs[N]-gm.q)*dirs[N]
    e1=pm(dirs[0],pred)/w1
    lhs=dirs[0]; rhs=gm.O*direc(LN,Y[N])
    # (7.5) uses Y_{i2} instead of q_m (they differ by about r^N), so the same up to a tiny error
    e2=pm(lhs,rhs)/w1
    print("   N=%d:"%N, m.nstr(e1,4), m.nstr(e2,4))
# --- (7.7)
print("(7.7): error / (M^{-2e} w1^2)")
for w1 in (mpf('1e-2'),mpf('1e-3'),mpf('1e-4')):
    s=w1*mpf('.3'); cell=mpf('.1')     # cell = M^{-2 eps'}
    worst=0
    for rep in range(200):
        O=randO(3); e2=randO(3)[:,0]
        z=rv(3); z=z-dot(z,O*e2)*(O*e2); e1=O*e2+w1*z; e1=e1/nrm(e1)
        s1=cell*mpf(random.uniform(-1,1)); s2=mpf(random.uniform(-1,1))
        n1=rv(3); n1=n1-dot(n1,e1)*e1; n1=s*cell*n1
        n2=rv(3); n2=n2-dot(n2,e2)*e2; n2=s*n2
        val=dot(s1*e1+n1,O*(s2*e2+n2))
        worst=max(worst,abs(val-s1*s2)/(cell*w1**2))
    print("   w1=%s:"%m.nstr(w1,2), m.nstr(worst,4))
