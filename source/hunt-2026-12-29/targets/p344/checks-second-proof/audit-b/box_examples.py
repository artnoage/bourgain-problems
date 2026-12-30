# "Coherent box examples" as an attack on Lemmas 7.3(a), 7.4, 7.6, (7.12), 7.10.
# Wave m: all caps with frequencies z in a convex set P_m inside the hyperplane H_m (|z|<=1), equal coefficients, all in phase at x_lambda=0.
# H_m = {z : (e_m + 2 C_m g).z ~ const}: to first order H_m = e_m^perp, and labels g = B z.
# r = T^{-1/2};  P_m = ellipsoid with semi-axes r*alpha^{s_j} in directions u_j (j=1..n-1), s_j >= 0.
# alpha^{-x_m} = |P_m cap ball(r)|/|P_m| ;  U_lambda = {x: |x|<=1/r, |x.(z-z')|<=1 on every P_m}
# M_ml: heaviest slab {|D.g - a|<=r}, |D-e_l|<=kappa1:  alpha^{M_ml} = min_D max(1, width of P_m in the direction B D / r)
# (true coherent sums of this type satisfy all hypotheses of 7.4 up to alpha^{o(1)}).
import numpy as np, itertools, mpmath as mp
rng=np.random.default_rng(5)
LA=np.log(10.0)*60    # log alpha ; all exponents are computed as logs / LA ; use mpmath with enough digits
mp.mp.dps=200
def logdet_plus(vecs,ss,n):
    # 0.5*log_alpha det(I + sum alpha^{2 s} u u^T)
    M=mp.eye(n)
    for u,s in zip(vecs,ss):
        c=mp.e**(2*s*LA)
        for a in range(n):
            for b in range(n):
                M[a,b]+=c*u[a]*u[b]
    return float(mp.log(mp.det(M))/2/LA)
def width_min(B,vecs,ss,el,kap,n):
    # min over |D-el|<=kap of max_j alpha^{s_j}|(B D).u_j| : minimise quadratic form q(D)=sum alpha^{2s}(BD.u)^2 on the ball: trust region
    G=mp.zeros(n,n)
    for u,s in zip(vecs,ss):
        bu=[sum(B[a,b]*u[b] for b in range(n)) for a in range(n)]
        c=mp.e**(2*s*LA)
        for a in range(n):
            for b in range(n): G[a,b]+=c*bu[a]*bu[b]
    ev,Q=mp.eigsy(G)
    ev=[max(ev[i],mp.mpf(10)**(-150)) for i in range(n)]
    e=[Q[el,i] for i in range(n)]       # Q^T e_l
    # D = e_l + y ; minimise sum ev (e+y)^2 with |y|<=kap : y_i = -ev_i e_i/(ev_i+lam)
    def ny(lam): return mp.sqrt(sum((ev[i]*e[i]/(ev[i]+lam))**2 for i in range(n)))
    if ny(0)<=kap: val=mp.mpf(0)
    else:
        lo=mp.mpf(-600); hi=mp.mpf(600)
        for _ in range(700):
            mid=(lo+hi)/2
            if ny(mp.mpf(10)**mid)>kap: lo=mid
            else: hi=mid
        lam=mp.mpf(10)**hi
        val=sum(ev[i]*(lam*e[i]/(ev[i]+lam))**2 for i in range(n))
    if val<=1: return 0.0
    return float(mp.log(val)/2/LA)
def orth_basis(vs,n):
    Q=[]
    for v in vs:
        v=np.array(v,float)
        for q in Q: v=v-(v@q)*q
        for q in Q: v=v-(v@q)*q
        if np.linalg.norm(v)>1e-6: Q.append(v/np.linalg.norm(v))
    return Q
def example(n,cstar=0.05,kap=1e-3):
    # vector v
    v=np.zeros(n)
    ones=rng.choice(n,2,replace=False)
    for j in range(n): v[j]=rng.choice([0.0,1e-3*rng.uniform(),rng.uniform(cstar,1),1.0],p=[.35,.15,.25,.25])
    v[ones]=1
    # B
    Q,_=np.linalg.qr(np.column_stack([v/np.linalg.norm(v),rng.normal(size=(n,n-1))])); P=Q[:,1:]
    if rng.uniform()<.5: Bm=P@P.T
    else:
        O,_=np.linalg.qr(rng.normal(size=(n-1,n-1))); Bm=P@O@np.diag(np.exp(rng.uniform(-1,1,size=n-1)))@O.T@P.T
    e=np.eye(n)
    waves=[]
    special=[v]+[e[j] for j in range(n)]+[np.linalg.pinv(Bm)@e[j] for j in range(n)]+[Bm@e[j] for j in range(n)]+[rng.normal(size=n) for _ in range(2)]
    # common random direction list so that different waves may share directions
    for m in range(n):
        # the hyperplane H_m: frequencies satisfy z_m = - C_m (2 g . z) with g=0 centre => e_m^perp
        proj=lambda x: x-x[m]*e[m]
        idx=rng.permutation(len(special))
        vs=[proj(special[i]) for i in idx[:n+3]]+[proj(rng.normal(size=n)) for _ in range(n)]
        U=orth_basis(vs,n)[:n-1]
        k=rng.integers(0,n)     # number of long axes
        s=np.zeros(n-1); s[:k]=np.sort(rng.choice([.25,.5,1.0,rng.uniform()],size=k))[::-1] if k>0 else []
        waves.append((U,s))
    return v,Bm,waves
def evaluate(n,v,Bm,waves,cstar=0.05,kap=1e-3):
    x=[logdet_plus(U,s,n)-0.5*(n-1)*0 for U,s in waves]
    # subtract nothing: axes with s=0 contribute O(1)
    c=logdet_plus([u for U,s in waves for u in U],[t for U,s in waves for t in s],n)
    M=np.zeros((n,n))
    for m,(U,s) in enumerate(waves):
        for l in range(n):
            if l!=m: M[m,l]=width_min(Bm,U,s,l,kap,n)
    X=sum(x); d=(n-1)*c-X
    return np.array(x),c,d,M
tol=0.08    # kappa1=1e-3 costs log(1000)/LA = 0.05
bad=0; worst={'7.3a':9,'7.4':9,'7.6':9,'7.12':9,'7.10':9}
for n in (3,4):
    q=1+ (1/(n-2))*0.95
    for trial in range(400 if n==3 else 250):
        v,Bm,waves=example(n)
        x,c,d,M=evaluate(n,v,Bm,waves)
        far=[m for m in range(n) if v[m]<0.05]
        r={}
        r['7.3a']=d
        for m in range(n):
            if m in far: r['7.6']=min(r.get('7.6',9),M[m].sum()+d-x[m])
            else: r['7.4']=min(r.get('7.4',9),M[m].sum()-x[m])
        r['7.12']=M.sum()-(x.sum()-(n-2)*d)
        # Lemma 7.10: some l with (7.13)
        r['7.10']=max((q-1)*sum(M[m,l] for m in range(n) if m!=l)-q*(x.sum()-x[l])+(n-1)*c for l in range(n))
        for k_,val in r.items():
            if val<worst[k_]: worst[k_]=val
            if val<-tol: bad+=1; print('VIOLATION',k_,n,val,'v',np.round(v,3),'x',np.round(x,3),'c',round(c,3),'d',round(d,3)); print(np.round(M,3))
print('worst slacks (must be >= -o(1)):',{k:round(v,4) for k,v in worst.items()},' violations beyond tol:',bad)
