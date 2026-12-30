# Second, coordinate-free derivation of Section 6.5: the new coordinates are DEFINED by the linear forms
#   Z_i = N_i.z/R^2 ,  Z_{r+1} = N_{r+1}.z/R^2 ,  Z_k = C_k N_k.z/R (k<=r, k!=i) ,  Z_iota = omega_iota^T B z / R (iota>r+1),
# N_iota = e_iota/C_iota + 2 g_iota ,  N_{r+1} = e_i + 2 g_{r+1} (gradients of w at the centres of the windows), omega = B-orthonormal basis of the common kernel.
# Checked: v_new := R^2 P^{-1} v = (C_new,0);  B_new v_new = 0 ;  B_new e = e ;  explicit lower bound
#   lambda_min^+(B_new) >= b_r / ( 4|B d0|^2 + sum_k (|n_k|+C_k|n_i|)^2 + (n-r-1)/b_r ) ,  n_iota = C_iota N_iota.
import mpmath as mp, random
mp.mp.dps=120
rnd=random.Random(3)
def rv(n): return [mp.mpf(rnd.gauss(0,1)) for _ in range(n)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def nrm(a): return mp.sqrt(dot(a,a))
def mv(M,v,n): return [sum(M[i,j]*v[j] for j in range(n)) for i in range(n)]
worst=mp.mpf(10)**9; err=0; mx=0; pn=0
for trial in range(600):
    n=rnd.choice([3,4,5,6]); r=rnd.randint(1,n-1)
    C=[mp.mpf(rnd.choice([1,1,rnd.uniform(0,1),10**(-rnd.uniform(1,12))])) for _ in range(r)]
    i=rnd.randrange(r); C[i]=mp.mpf(1)
    if r>=2:
        j=rnd.choice([a for a in range(r) if a!=i]); C[j]=mp.mpf(1)
    v=C+[mp.mpf(0)]*(n-r)
    # B: on span(e_1..e_r): random form with kernel v ; identity on V
    B=mp.eye(n)
    for a in range(r):
        for b in range(r): B[a,b]=0
    if r>=2:
        vs=[]
        for _ in range(r-1):
            x=rv(r); t=dot(x,C)/dot(C,C); x=[a-t*b for a,b in zip(x,C)]
            for y in vs: c=dot(x,y); x=[a-c*b for a,b in zip(x,y)]
            m=nrm(x); vs.append([a/m for a in x])
        for y in vs:
            lam=mp.e**(mp.mpf(rnd.uniform(-2,2)))
            for a in range(r):
                for b in range(r): B[a,b]+=lam*y[a]*y[b]
    ev=mp.eigsy(B,eigvals_only=True); ev=sorted(ev[j] for j in range(n)); br=min(ev[1],1/ev[-1])
    R=mp.mpf(10)**(-mp.mpf(rnd.uniform(2,20)))
    kap=mp.mpf('1e-3')
    def perp(size):
        x=rv(n); t=dot(x,v)/dot(v,v); x=[a-t*b for a,b in zip(x,v)]; m=nrm(x); return [a/m*size for a in x]
    g=[perp(kap*rnd.uniform(0,1)) for _ in range(r)]
    while True:
        d0=rv(n); m=nrm(d0); d0=[a/m*rnd.uniform(.5,1) for a in d0]
        if nrm(d0[r:])>0.2: break
    Bd=mv(B,d0,n)
    e=lambda a:[mp.mpf(1) if b==a else mp.mpf(0) for b in range(n)]
    N=[[x/C[a]+2*y for x,y in zip(e(a),g[a])] for a in range(r)]
    gr1=[x+R*y for x,y in zip(g[i],Bd)]
    N.append([x+2*y for x,y in zip(e(i),gr1)])
    Cn=[C[a]*R if a!=i else mp.mpf(1) for a in range(r)]+[mp.mpf(1)]
    rows=[[Cn[a]/R**2*x for x in N[a]] for a in range(r+1)]
    # common kernel of N_1..N_{r+1}: solve; basis then B-orthonormalise
    # use well-conditioned equivalent forms n_k, n_i, B d0
    F=[[C[a]*x for x in N[a]] for a in range(r)]+[Bd]
    ker=[]
    # Gram-Schmidt of the rows of F, then project random vectors
    q=[]
    for f in F:
        x=list(f)
        for y in q: c=dot(x,y); x=[a-c*b for a,b in zip(x,y)]
        for y in q: c=dot(x,y); x=[a-c*b for a,b in zip(x,y)]
        m=nrm(x); q.append([a/m for a in x])
    for _ in range(n-r-1):
        x=rv(n)
        for _2 in range(2):
            for y in q: c=dot(x,y); x=[a-c*b for a,b in zip(x,y)]
        for y in ker: c=dot(y,mv(B,x,n)); x=[a-c*b for a,b in zip(x,y)]
        m=mp.sqrt(dot(x,mv(B,x,n))); ker.append([a/m for a in x])
    for y in ker: rows.append([a/R for a in mv(B,y,n)])
    Pi=mp.matrix(n,n)
    for a in range(n):
        for b in range(n): Pi[a,b]=rows[a][b]
    P=Pi**-1
    Bn=(P.T*B*P)/R**2
    vn=[R**2*x for x in mv(Pi,v,n)]
    target=Cn+[mp.mpf(0)]*(n-r-1)
    err=max(err,nrm([a-b for a,b in zip(vn,target)]),nrm(mv(Bn,target,n)))
    for a in range(r+1,n): err=max(err,nrm([x-y for x,y in zip(mv(Bn,e(a),n),e(a))]))
    # orthogonality of all labels: P^T a /R^2 . v_new = a.v for random a perp v
    a=perp(mp.mpf(1)); err=max(err,abs(dot(mv(P.T,a,n),target))/R**2)
    # gradients
    for a in range(r+1):
        G=[x/R**2 for x in mv(P.T,N[a],n)]; err=max(err,nrm([x-y/Cn[a] for x,y in zip(G,e(a))])*Cn[a])
    ev=mp.eigsy(Bn,eigvals_only=True); ev=sorted(ev[j] for j in range(n))
    ni=[C[i]*x for x in N[i]]
    bound=br/(4*dot(Bd,Bd)+sum((C[k]*nrm(N[k])+C[k]*nrm(ni))**2 for k in range(r) if k!=i)+(n-r-1)/br)
    worst=min(worst,ev[1]/bound); mx=max(mx,ev[-1])
    pe=mp.eigsy((P.T*P)/R**2,eigvals_only=True); pn=max(pn,mp.sqrt(max(pe[j] for j in range(n))))
print('max error of the identities: %.3g'%float(err))
print('min of lambda_min^+(B_new)/(explicit bound): %.4g   (must be >=1);  max eigenvalue of B_new: %.4g'%(float(worst),float(mx)))
print('max of |P|/R (step 5 of the second derivation; |(d0)_V|>0.2): %.4g'%float(pn))
