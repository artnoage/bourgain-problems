# Lemma 1.1, d = 1: the extension operator of the proof, implemented literally (rho = dist/20, greedy maximal disjoint balls B(z_j,rho/5),
# psi_j, phi_j), with derivatives up to order k by truncated Taylor arithmetic in mpmath (40 digits).
# S = clustered finite subsets of {0} u {2^-n} u random points: sup |f^(k)| on O  /  ||P||_S  must stay bounded when the cluster scale -> 0.
import mpmath as mp, random
mp.mp.dps=40
random.seed(3)
K=5
def mul(a,b,n): return [mp.fsum(a[i]*b[m-i] for i in range(m+1)) for m in range(n+1)]
def inv(a,n):
    r=[1/a[0]]
    for m in range(1,n+1): r.append(-mp.fsum(a[i]*r[m-i] for i in range(1,m+1))/a[0])
    return r
def expT(a,n):
    r=[mp.e**a[0]]
    for m in range(1,n+1): r.append(mp.fsum(i*a[i]*r[m-i] for i in range(1,m+1))/m)
    return r
def h(a,n):          # exp(-1/t) for t>0, Taylor series a -> h(a)
    if a[0]<=mp.mpf(10)**-3: return [mp.mpf(0)]*(n+1)     # exp(-1000): negligible
    return expT([-c for c in inv(a,n)],n)
def psi(t,n):        # =1 for |t|<=1, 0 for |t|>=2, smooth;  t = truncated series
    if t[0]<0: t=[-c for c in t]
    if t[0]<=1: return [mp.mpf(1)]+[mp.mpf(0)]*n
    if t[0]>=2: return [mp.mpf(0)]*(n+1)
    u=[2-t[0]]+[-c for c in t[1:]]; v=[t[0]-1]+list(t[1:])
    A=h(u,n);B=h(v,n)
    return mul(A,inv([p+q for p,q in zip(A,B)],n),n)
def polyT(P,x,z,n):  # polynomial with Taylor coefficients P[i]=d^i P(x)/i! at x; its series at z
    k=len(P); w=z-x
    return [mp.fsum(P[i]*mp.binomial(i,m)*w**(i-m) for i in range(m,k)) if m<k else mp.mpf(0) for m in range(n+1)]
def norm(S,P,k):
    best=mp.mpf(0)
    for a in range(len(S)):
        for b in range(len(S)):
            if a==b: continue
            q=polyT(P[b],S[b],S[a],k-1)
            for al in range(k):
                best=max(best,abs(P[a][al]-q[al])*mp.factorial(al)/abs(S[a]-S[b])**(k-al))
    return best
def dist(z,S): return min(abs(z-x) for x in S)
def centers(S):
    # inside a gap (a,b) of S the tangency condition |z'-z|=(rho(z)+rho(z'))/5, rho=dist/20, reads d'=d*99/101: explicit maximal family
    Z=[]; q=mp.mpf(99)/101
    pts=sorted(S)
    for a,b in zip(pts[:-1],pts[1:]):
        L=b-a; d=L/2; Z.append((a+b)/2)
        while d>L*mp.mpf('1e-3'):
            d*=q; Z.append(a+d); Z.append(b-d)
    return sorted(Z)
def ext(z,S,P,k,Z,near):
    n=k
    num=[mp.mpf(0)]*(n+1);den=[mp.mpf(0)]*(n+1)
    for zj,rj,xj,Pj in near:
        t=[(z-zj)/rj,1/rj]+[mp.mpf(0)]*(n-1)
        if abs(t[0])>=2: continue
        ps=psi(t[:n+1],n)
        q=polyT(Pj,xj,z,n)
        num=[a+b for a,b in zip(num,mul(ps,q,n))]; den=[a+b for a,b in zip(den,ps)]
    assert den[0]>=1-mp.mpf(10)**-20, (z,den[0])
    return mul(num,inv(den,n),n)
def run(k,levels,rand):
    S=[mp.mpf(0)]+[mp.mpf(2)**-i for i in range(levels)]
    S+= [mp.mpf(random.random()) for _ in range(rand)]
    S=sorted(set(S))
    # jets: random superposition of functions living at different scales, then normalised
    P=[]
    comps=[(mp.mpf(2)**random.uniform(0,levels+1),random.uniform(0,6.28),random.choice([-1,1])) for _ in range(12)]
    for x in S:
        c=[mp.mpf(0)]*k
        for w,ph,e in comps:
            for i in range(k): c[i]+=e*w**(i-k)*mp.sin(w*x+ph+i*mp.pi/2)/mp.factorial(i)
        P.append(c)
    # perturb by independent jets of the size allowed by the distance to the nearest point
    for a,x in enumerate(S):
        dd=min(abs(x-y) for y in S if y!=x)
        for i in range(k): P[a][i]+=random.uniform(-1,1)*dd**(k-i)
    N=norm(S,P,k)
    P=[[c/N for c in p] for p in P]
    Z=centers(S)
    info=[]
    for zj in Z:
        dj=dist(zj,S); xj=min(range(len(S)),key=lambda i:abs(S[i]-zj)); info.append((zj,dj/20,S[xj],P[xj]))
    worst=mp.mpf(0); jetdef=mp.mpf(0)
    for it in range(150):
        # sample z in a random gap, log-close to its ends
        a=random.randrange(len(S)-1); L=S[a+1]-S[a]
        z=S[a]+L*mp.mpf(10)**(-random.uniform(0.3,2.5)) if random.random()<.5 else S[a+1]-L*mp.mpf(10)**(-random.uniform(0.3,2.5))
        near=[t for t in info if abs(t[0]-z)<2*t[1]]
        f=ext(z,S,P,k,Z,near)
        worst=max(worst,abs(f[k])*mp.factorial(k))
        ix=min(range(len(S)),key=lambda i:abs(S[i]-z))
        q=polyT(P[ix],S[ix],z,k-1)
        for i in range(k): jetdef=max(jetdef,abs(f[i]-q[i])*mp.factorial(i)/abs(z-S[ix])**(k-i))
    return worst,jetdef
for k in (1,2,3):
    for levels in (4,10,20,30):
        r=[run(k,levels,4) for _ in range(3)]
        print(flush=True,*["k=%d cluster scale 2^-%d: sup|f^(k)|/||P|| = %s ; sup |d^i(f-P_x)(z)|/|z-x|^(k-i) = %s"%(k,levels-1,mp.nstr(max(a for a,b in r),5),mp.nstr(max(b for a,b in r),5))])
