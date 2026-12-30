# Test F: second derivation of Lemma 2.
# F1: Remez inequality for a Hoelder law from Lagrange interpolation at quantiles, complex point x:
#     rho({v in I: |P(v)|<=s}) <= C_rho q^{1-alpha} (2 e Dd)^alpha (s/|P(x)|)^{alpha/q}, |x-v|<=Dd on I.
# F2: the whole of Lemma 2 in a tuned worst case: 2 sqrt(lambda_1)-sqrt(lambda_2) tuned such that F^ has a double zero in v.
import numpy as np, mpmath as mp, math, random
rng=np.random.default_rng(3)
def cantorF(x):
    x=np.clip(np.asarray(x,float),0,1); out=np.zeros_like(x); f=0.5; y=x.copy(); done=np.zeros(x.shape,bool)
    for _ in range(45):
        y3=y*3; d=np.floor(y3); d=np.where(d>2,2,d)
        out=np.where(done,out,np.where(d==1,out+f,np.where(d==2,out+f,out))); done|=(d==1); y=y3-d; f/=2
    return np.where(x>=1,1.0,out)
def measure(P,s,F):   # P real coefficients (np.poly1d), set |P|<=s in [0,1]
    r=np.concatenate([np.roots((P-s).c),np.roots((P+s).c)]); r=np.sort(np.real(r[np.abs(r.imag)<1e-9])); r=r[(r>0)&(r<1)]
    t=np.concatenate([[0],r,[1]]); mid=(t[1:]+t[:-1])/2; ok=np.abs(P(mid))<=s
    return float(np.sum((F(t[1:])-F(t[:-1]))[ok]))
worst={}
for law,F,al in (('unif',lambda x:np.clip(x,0,1),1.0),('cantor',cantorF,math.log(2)/math.log(3))):
    for t in range(6000):
        q=int(rng.integers(1,7)); kind=rng.integers(0,3)
        if kind==0: rt=rng.uniform(-.2,1.2,q)
        elif kind==1: rt=np.full(q,rng.uniform(0,1))
        else: rt=0.5+0.5*np.cos(np.pi*(np.arange(q)+.5)/q)
        P=np.poly1d(np.poly(rt)); s=10**rng.uniform(-6,0); 
        x=complex(rng.uniform(-1,2),rng.uniform(-1,1)*rng.integers(0,2)); Dd=max(abs(x),abs(x-1))
        if abs(P(x))==0: continue
        m=measure(P,s,F); b=q**(1-al)*(2*math.e*Dd)**al*(s/abs(P(x)))**(al/q)
        if b<1 or True: worst[law]=max(worst.get(law,0),m/b)
print("F1: largest ratio measure/bound (must be <=1):",worst)
mp.mp.dps=70
def F2(seed,kv=(2,-1)):
    random.seed(seed); R=12; z=10; c0=mp.mpf('0.6'); base=2+c0
    pts=[x for x in range(-R,R+1) if x!=z]; ind={x:i for i,x in enumerate(pts)}; n=len(pts)
    V={x:base+mp.mpf(3)+mp.mpf('1.4')*mp.mpf(random.random()) for x in pts}
    V[-3]=mp.mpf('3.0'); V[-4]=mp.mpf('9.5')
    def data(V):
        A=mp.matrix(n,n)
        for x in pts:
            A[ind[x],ind[x]]=V[x]
            if x+1 in ind: A[ind[x],ind[x+1]]=1; A[ind[x+1],ind[x]]=1
        lam,Q=mp.eigsy(A); c=[sum(Q[ind[y],l] for y in (z-1,z+1) if y in ind)**2 for l in range(n)]
        cen=[max(range(n),key=lambda i:abs(Q[i,l])) for l in range(n)]
        return lam,c,[pts[i] for i in cen]
    lam,c,cen=data(V); 
    try: j1=cen.index(-3); j2=cen.index(-4)
    except ValueError: return None
    def vj(lam,c,j): return lam[j]-mp.fsum(c[l]/(lam[j]-lam[l]) for l in range(n) if l!=j)
    def crit(lam,c):
        ch=[c[j1]/(2*mp.sqrt(lam[j1])),c[j2]/(2*mp.sqrt(lam[j2]))]; v1,v2=vj(lam,c,j1),vj(lam,c,j2)
        r=mp.sqrt(kv[0]*ch[0]/(-kv[1]*ch[1]))   # (v1-v)/(v2-v) = +- r
        res=[]
        for t in (r,-r):
            v=(v1-t*v2)/(1-t); res.append((v,kv[0]*ch[0]/(v1-v)+kv[1]*ch[1]/(v2-v)))
        return res,v1,v2,ch
    # tune V[-3] so that a0'+r(v_crit)=0 for the critical point closest to the middle
    for it in range(30):
        res,v1,v2,ch=crit(lam,c); w=min(res,key=lambda t:abs(t[0]-(v1+v2)/2)); a0=kv[0]*mp.sqrt(lam[j1])+kv[1]*mp.sqrt(lam[j2]); g=a0+w[1]
        if abs(g)<mp.mpf(10)**-60: break
        V[-4]-=g/(kv[1]/(2*mp.sqrt(lam[j2]))); lam,c,cen2=data(V); j1=cen2.index(-3); j2=cen2.index(-4)
    vc=w[0]; gam=min(1,min(lam[i+1]-lam[i] for i in range(n-1)))
    m=3; sigma1=min(mp.mpf(1)/2,abs(v1-v2)/(2*mp.sqrt(m)))/4; cst=max(c[j1],c[j2])
    B=base+11; L1=B+2+2/gam
    if not cst<=sigma1**2*gam**2/40: return None
    def ej(j,x,v):
        e=c[j]/(v-x)
        for _ in range(80):
            tau=e+mp.fsum(c[l]*e/((lam[j]-lam[l])*(lam[j]-lam[l]+e)) for l in range(n) if l!=j); e2=c[j]/(v-x+tau)
            if abs(e2-e)<mp.mpf(10)**-68*abs(e2): break
            e=e2
        return e2
    F=lambda x: kv[0]*mp.sqrt(lam[j1]+ej(j1,x,v1))+kv[1]*mp.sqrt(lam[j2]+ej(j2,x,v2))
    err=abs(F(vc)); out=[]
    C1=(mp.mpf(9)/2+mp.mpf(8)/9)/mp.sqrt(c0)
    for ex in range(4,int(-mp.log10(max(err,mp.mpf(10)**-60)/cst)),4):
        kap=cst*mp.mpf(10)**(-ex); lo=0
        # length of the set near vc by bisection on both sides
        L=mp.mpf(0)
        for sgn in (1,-1):
            h=mp.mpf(10)**-40
            while abs(F(vc+sgn*h))<=kap and h<abs(v1-v2)/2: h*=2
            a=h/2; b=h
            for _ in range(60):
                mid=(a+b)/2
                if abs(F(vc+sgn*mid))<=kap: a=mid
                else: b=mid
            L+=a
        om=2*mp.sqrt(B+2)*(sigma1*kap/cst+C1*m*cst/(gam**2*sigma1**2)); bound=m*(1/mp.mpf(11))*48*L1**2/sigma1*om**(mp.mpf(1)/m)
        bound2=(1/mp.mpf(11))*33*L1**2/sigma1*om**(mp.mpf(1)/2)
        out.append((ex,L/11,bound,bound2,om))
    return cst,gam,err,abs(v1-v2),out
for seed in range(12):
    o=F2(seed)
    if o is None: continue
    cst,gam,err,dv,out=o
    print("F2 seed %d: c_*=%s gamma=%s |v1-v2|=%s |F^(v_crit)|=%s"%(seed,mp.nstr(cst,3),mp.nstr(gam,3),mp.nstr(dv,3),mp.nstr(err,3)))
    for ex,L,b,b2,om in out: print("     kappa=c_* 1e-%d: rho-measure near double zero %s ; bound Lemma 2 (exponent 1/m) %s ; bound of second derivation (exponent 1/q, q=2) %s ; omega=%s"%(ex,mp.nstr(L,3),mp.nstr(b,3),mp.nstr(b2,3),mp.nstr(om,3)))
