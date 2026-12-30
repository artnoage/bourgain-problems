# Test B: case (I), deterministic part of Lemma 2, 60 digits. Checks (2.2), eigenvalue property of lambda_j+e_j(v), the
# expansion of the square root with an explicit constant, the lower bound at v_+-, for random boxes D=1 and D=2, density uniform or Cantor law
import mpmath as mp, random, itertools, sys, time
mp.mp.dps=60
random.seed(7)
def cantor():
    s=mp.mpf(0); f=mp.mpf(1)/3
    for i in range(80):
        s+=2*f*random.randint(0,1); f/=3
    return s
def box(D,R): return list(itertools.product(range(-R,R+1),repeat=D))
def run(D,R,law,c0,width,z,sigma1,m,verbose=True):
    pts=[x for x in box(D,R) if x!=z]; ind={x:i for i,x in enumerate(pts)}; n=len(pts)
    base=2*D+mp.mpf(c0); B=base+width
    V={x:base+width*(cantor() if law=='cantor' else mp.mpf(random.random())) for x in pts}
    A=mp.matrix(n,n); G=mp.matrix(n,1)
    for x in pts:
        i=ind[x]; A[i,i]=V[x]
        for d in range(D):
            y=list(x); y[d]+=1; y=tuple(y)
            if y in ind: A[i,ind[y]]=1; A[ind[y],i]=1
    for d in range(D):
        for s in (1,-1):
            y=list(z); y[d]+=s; y=tuple(y)
            if y in ind: G[ind[y]]=1
    lam,Q=mp.eigsy(A)
    c=[(G.T*Q[:,l])[0]**2 for l in range(n)]
    gam=min(1,min(lam[i+1]-lam[i] for i in range(n-1)))
    v=[lam[j]-mp.fsum(c[l]/(lam[j]-lam[l]) for l in range(n) if l!=j) for j in range(n)]
    assert all(abs(x)<=B+2*D+2*D/gam for x in v)
    sig=2*mp.sqrt(m)*sigma1
    cand=[j for j in range(n) if c[j]<=sigma1**2*gam**2/(40*D)]
    random.shuffle(cand); J=[]
    for j in cand:
        if all(abs(v[i]-v[j])>=sig for i in J) and len(J)<m: J.append(j)
    if not J: return None
    ks=[]; left=m
    for t,j in enumerate(J):
        mx=left-(len(J)-t-1); k=random.randint(1,mx); left-=k; ks.append(k*random.choice([1,-1]))
    estar=sigma1*gam**2/(20*D)
    def tau(j,e): return e+mp.fsum(c[l]*e/((lam[j]-lam[l])*(lam[j]-lam[l]+e)) for l in range(n) if l!=j)
    def ej(j,x):
        e=c[j]/(v[j]-x)
        for _ in range(60):
            e2=c[j]/(v[j]-x+tau(j,e))
            if abs(e2-e)<mp.mpf(10)**(-57)*abs(e2): e=e2; break
            e=e2
        return e
    C=(mp.mpf(9)*D/2+mp.mpf(8)/9)/mp.sqrt(c0)
    worst={'e1':0,'e2':0,'sq':0,'eig':0,'tot':0}
    xs=[v[J[0]]+sigma1,v[J[0]]-sigma1]+[mp.mpf(random.uniform(float(-B),float(B))) for _ in range(12)]+[v[j]+random.choice([1,-1])*sigma1*mp.mpf(random.uniform(1,3)) for j in J for _ in range(2)]
    chat=[c[j]/(2*mp.sqrt(lam[j])) for j in range(n)]
    a0=mp.fsum(k*mp.sqrt(lam[j]) for k,j in zip(ks,J))
    cst=max(c[j] for j in J)
    for x in xs:
        if any(abs(x-v[j])<sigma1*(1-mp.mpf(10)**-40) for j in J): continue
        F=mp.mpf(0); r=mp.mpf(0)
        for k,j in zip(ks,J):
            e=ej(j,x); d=abs(x-v[j])
            worst['e1']=max(worst['e1'],abs(e)/(4*c[j]/(3*d)))
            worst['e2']=max(worst['e2'],abs(e-c[j]/(v[j]-x))/(9*D*c[j]**2/(gam**2*d**3)))
            E=lam[j]+e
            sec=x-E-mp.fsum(c[l]/(lam[l]-E) for l in range(n))    # secular equation of H_v: v - E - sum c_l/(lam_l - E) = 0
            worst['eig']=max(worst['eig'],abs(sec)/(1+abs(c[j]/e)))
            worst['sq']=max(worst['sq'],abs(mp.sqrt(E)-mp.sqrt(lam[j])-chat[j]/(v[j]-x))/(C*c[j]**2/(gam**2*sigma1**3)))
            F+=k*mp.sqrt(E); r+=k*chat[j]/(v[j]-x)
        worst['tot']=max(worst['tot'],abs(F-a0-r)/(m*C*cst**2/(gam**2*sigma1**3)))
    # lower bound at v_+-
    j0=max(J,key=lambda j:chat[j]); hs=chat[j0]
    val=[abs(a0+mp.fsum(k*chat[j]/(v[j]-x) for k,j in zip(ks,J))) for x in (v[j0]+sigma1,v[j0]-sigma1)]
    lb=max(val)/(hs/(2*sigma1))
    if verbose: print("D=%d n=%d %-6s |J|=%d k=%s gamma=%s c_*=%s | ratios (must be <=1): |e|:%.3f  err e:%.2e  err sqrt:%.2e  err F:%.2e | secular eq.:%.1e | max|a0'+r|/(c^/(2s1)) at v+-: %s (must be >=1)"%(D,n,law,len(J),ks,mp.nstr(gam,3),mp.nstr(cst,3),worst['e1'],worst['e2'],worst['sq'],worst['tot'],worst['eig'],mp.nstr(lb,5)))
    return worst,lb
bad=0; cnt=0
for D,R,z,w in ((1,14,(9,),8),(1,14,(10,),3),(2,3,(2,2),40),(2,3,(3,0),25)):
    for law in ('unif','cantor'):
        for rep in range(4):
            for m in (2,5):
                out=run(D,R,law,mp.mpf('0.5'),w,z,mp.mpf(10)**-2 if D==1 else mp.mpf(10)**-1,m,verbose=(rep==0))
                if out is None: continue
                cnt+=1; wst,lb=out
                if max(wst['e1'],wst['e2'],wst['sq'],wst['tot'])>1 or lb<1 or wst['eig']>mp.mpf(10)**-30: bad+=1; print("BAD",D,law,m,wst,lb)
print("cases:",cnt,"violations:",bad)
