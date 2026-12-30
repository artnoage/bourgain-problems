# Toy version of Section 7, Steps 2-6, for v on T^2 and tau=0,1,2,-1: block with two resonant sites.
import mpmath as mp, random
mp.mp.dps=40
random.seed(5)
w1=mp.sqrt(3)-1; w2=(mp.sqrt(5)-1)/2; lam=mp.mpf(60); b=12
def v(x,y): return mp.cos(2*mp.pi*x)+mp.cos(2*mp.pi*y)/2
def orb(tau,k,x,y): return x+tau*k*y+k*w1+mp.mpf(tau*k*(k-1))/2*w2, y+k*w2
def tri(tau,x,y,E,L,skip=()):
    idx=[k for k in L if k not in skip]; n=len(idx); M=mp.zeros(n)
    for i,k in enumerate(idx):
        X,Y=orb(tau,k,x,y); M[i,i]=lam*v(X,Y)-E
        if i+1<n and idx[i+1]==k+1: M[i,i+1]=1; M[i+1,i]=1
    return M
def phi_schur(tau,x,y,E,L,V):
    rest=[k for k in L if k not in V]; G=tri(tau,x,y,E,rest)**-1; pos={k:i for i,k in enumerate(rest)}
    n=len(V); S=mp.zeros(n)
    for i,k in enumerate(V):
        for j,l in enumerate(V):
            if k==l: X,Y=orb(tau,k,x,y); S[i,j]+=lam*v(X,Y)-E
            if abs(k-l)==1: S[i,j]+=1
            for a in (k-1,k+1):
                for c in (l-1,l+1):
                    if a in pos and c in pos: S[i,j]-=G[pos[a],pos[c]]
    return mp.det(S)
L=list(range(b))
for tau in (0,1,2,-1):
    # two resonant sites k1<k2: solve v(T^k1 z)=v(T^k2 z)=e
    done=False
    while not done:
        k1,k2=sorted(random.sample(range(1,b-1),2)); 
        if k2-k1<2: continue
        e=mp.mpf(random.uniform(-0.8,0.8))
        try:
            s=mp.findroot(lambda x,y:[v(*orb(tau,k1,x,y))-e,v(*orb(tau,k2,x,y))-e],(random.random(),random.random()))
        except Exception: continue
        x0,y0=s[0],s[1]
        if abs(mp.im(x0))>1e-20 or abs(mp.im(y0))>1e-20: continue
        x0,y0=mp.re(x0),mp.re(y0)
        others=min(abs(v(*orb(tau,k,x0,y0))-e) for k in L if k not in (k1,k2))
        dx=min(abs(mp.sin(2*mp.pi*orb(tau,k,x0,y0)[0])) for k in (k1,k2))
        if others<0.15 or dx<0.3: continue
        done=True
    E=lam*e; V=[k1,k2]
    # check of Lemma 3(a)
    xx,yy=x0+mp.mpc(0.003,0.002),y0+mp.mpc(0.001,-0.002)
    lhs=mp.det(tri(tau,xx,yy,E,L)); rhs=mp.det(tri(tau,xx,yy,E,L,V)); 
    ph=lambda x,y: phi_schur(tau,x,y,E,L,V)
    err3=abs(lhs-rhs*ph(xx,yy))/abs(lhs)
    rx=mp.mpf('0.008'); ry=mp.mpf('0.00002')  # must be small against rx/(tau b), as r_y=lambda^(-5D1) in the note
    NN=48
    def zeros(y):
        # number of zeros and power sums by the argument principle (trapezoidal rule), then roots of the polynomial
        pts=[rx*mp.expjpi(mp.mpf(2*i)/NN) for i in range(NN)]; h=mp.mpf(10)**-12
        val=[ph(x0+p,y) for p in pts]; der=[(ph(x0+p+h,y)-ph(x0+p-h,y))/(2*h) for p in pts]
        ps=[sum(p**(k+1)*d/v_ for p,d,v_ in zip(pts,der,val))/NN for k in range(4)]
        n=int(mp.nint(mp.re(ps[0]))); assert abs(ps[0]-n)<1e-3, ps[0]
        if n==0: return []
        # refine by Newton from Newton identities (n<=2)
        if n==1: g=[ps[1]]
        else:
            s1,s2=ps[1],ps[2]; p2=(s1**2-s2)/2; di=mp.sqrt(s1**2-4*p2); g=[(s1+di)/2,(s1-di)/2]
        return [mp.findroot(lambda x: ph(x,y),x0+t,tol=1e-50,verify=False) for t in g]
    d=2; mons=[(i,j) for i in range(d+1) for j in range(d+1-i)]
    co={m:mp.mpc(random.uniform(-1,1),random.uniform(-1,1)) for m in mons}; mx=max(abs(c) for c in co.values()); co={m:c/mx for m,c in co.items()}
    Q=lambda y,x: sum(c*(y-y0)**i*(x-x0)**j for (i,j),c in co.items())
    R=lambda y: mp.fprod(Q(y,z) for z in zeros(y))
    MM=12
    ns=set(); vals=[]
    for i in range(MM):
        y=y0+ry*mp.expjpi(mp.mpf(2*i)/MM); Z=zeros(y); ns.add(len(Z)); vals.append(mp.fprod(Q(y,z) for z in Z))
    Z0=zeros(y0); mv=abs(sum(vals)/MM-mp.fprod(Q(y0,z) for z in Z0))
    # eigenvalue at the zeros
    ev=max(abs(mp.det(tri(tau,z,y0,E,L)))/lam**b for z in Z0)
    # Step 6
    k=k2; x0p,y0p=orb(tau,k,x0,y0)
    # Q o T^{-k}: X = X' - tau k Y'
    cop={}
    for (i,j),c in co.items():
        for r in range(j+1):
            key=(i+j-r,r); cop[key]=cop.get(key,0)+c*mp.binomial(j,r)*(-tau*k)**(j-r)
    Qp=lambda y,x: sum(c*(y-y0p)**i*(x-x0p)**j for (i,j),c in cop.items())
    xt,yt=x0+mp.mpc(0.01,0.02),y0+mp.mpf('0.013'); X,Y=orb(tau,k,xt,yt)
    err6=abs(Qp(Y,X)-Q(yt,xt)); deg=max(i+j for (i,j) in cop)
    nm=max(abs(c) for c in cop.values())
    print(f"tau={tau}: sites {k1},{k2}; Lemma 3(a) rel.err {mp.nstr(err3,3)}; n on the circle {ns}; centre n={len(Z0)}; mean value defect of R {mp.nstr(mv,3)}; det at zeros/lam^b {mp.nstr(ev,3)}; Step 6 identity err {mp.nstr(err6,3)}, degree {deg}, norm ratio {mp.nstr(nm,4)} >= {mp.nstr(1/mp.mpf((1+abs(tau)*k))**d/4,3)}")
