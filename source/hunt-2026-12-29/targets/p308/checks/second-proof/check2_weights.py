"""check2: Section 3 and Lemma 8.1.
(a) Lemma 3.1 for unions of intervals: |calA|<=pi, 0<=a<=1, B=calA/pi (quadrature against closed form);
(b) the mu-formula of Lemma 8.1 against direct quadrature, and max|mu|;
(c) Lemma 3.3: sup over zeta of |E_f F-F(z)|^2/(E_f|F-F(z)|^2) divided by omega(h)+(w/h)^(1/2), for rough b."""
import numpy as np
rng=np.random.default_rng(5)
def rand_union(k,lo=-1.,hi=1.):
    p=np.sort(rng.uniform(lo,hi,2*k)); return p.reshape(k,2)
def hfun(zeta,I):   # (1/(pi i)) int_A dv/(v-zeta)
    zeta=np.asarray(zeta,complex); s=np.zeros(zeta.shape,complex)
    for a,b in I: s+=np.log((b-zeta)/(a-zeta)) if np.all(zeta.imag!=0) else 0
    return s/(1j*np.pi)
def Bfun(zeta,I): w=np.exp(1j*np.pi*hfun(zeta,I)/2); return (w-1)/(w+1)
def afun(v,I):     # explicit density: v in A: w=i*tau, tau=exp(-pi*Im h/2)
    s=np.zeros(v.shape); ins=np.zeros(v.shape,bool)
    for a,b in I: s+=np.log(np.abs((b-v)/(a-v))); ins|=(v>a)&(v<b)
    # h = s/(i pi)+1_A -> Im h=-s/pi
    tau=np.exp(s/2); return np.where(ins,2*tau/(1+tau**2),0.)
def gl(I,n=60,gr=14):     # graded Gauss-Legendre nodes on the intervals (endpoint singularities)
    x,w=np.polynomial.legendre.leggauss(n); X=[];Wt=[]
    for a,b in I:
        m=(a+b)/2; r=(b-a)/2
        ed=np.concatenate([[0],2.**np.arange(-gr*2,1,1)])*r
        for j in range(len(ed)-1):
            for s in (-1,1):
                l,u=ed[j],ed[j+1]; t=(l+u)/2+(u-l)/2*x
                X.append(a+t if s<0 else b-t); Wt.append((u-l)/2*w)
    return np.concatenate(X),np.concatenate(Wt)
ea=0; mx=0
for t in range(30):
    I=rand_union(rng.integers(1,6)); X,Wt=gl(I); a=afun(X,I)
    z=rng.uniform(-2,2,40)+1j*10**rng.uniform(-1.3,1,40)
    q=np.array([np.sum(Wt*a/(X-zz)) for zz in z]); B=Bfun(z,I)*np.pi
    ea=max(ea,np.abs(q-B).max()); assert a.min()>=0 and a.max()<=1+1e-12
    z=rng.uniform(-2,2,4000)+1j*10**rng.uniform(-8,1,4000); mx=max(mx,np.abs(Bfun(z,I)).max())
print("(a) |int a/(v-zeta) - pi B| max %.1e ; sup |calA|/pi = %.4f (<=1)"%(ea,mx))
em=0; mm=0
for t in range(60):
    I=rand_union(rng.integers(1,6)); X,Wt=gl(I); a=afun(X,I)
    c=rng.uniform(-1,1); s=10**rng.uniform(-1.,0); zeta=rng.uniform(-1.5,1.5)+1j*10**rng.uniform(-1.2,.5)
    P=s/np.pi/((X-c)**2+s*s); Zs=np.sum(Wt*P*a)
    if Zs<.05: continue
    q=c-1j*s-zeta; mu=q*q/s*(np.sum(Wt*P*a/(X-zeta))/Zs-1/q)
    xb=c+1j*s; mu2=-q/(np.pi*Zs)*(Bfun(np.array([zeta]),I)-Bfun(np.array([xb]),I))[0]*np.pi/(zeta-xb)
    em=max(em,abs(mu-mu2)/(1+abs(mu)))
worst=0
for t in range(400):     # sup of |mu|*Z_sigma (bounded by an absolute constant), small sigma and small Im zeta
    I=rand_union(rng.integers(1,8)); s=10**rng.uniform(-6,0,500); c=rng.uniform(-1,1,500); xb=c+1j*s
    zeta=c+10**rng.uniform(-6,0,500)*rng.choice([-1,1],500)+1j*10**rng.uniform(-8,.5,500); q=c-1j*s-zeta
    worst=max(worst,np.abs(q*(Bfun(zeta,I)-Bfun(xb,I))/(zeta-xb)).max())
print("(b) mu-formula rel.err %.1e ; sup Z_sigma|mu| = %.2f (proof: <= 24)"%(em,worst))
# (c) rough b on W=[-h,h], h=1, v_2=0: b=1 except on random holes; exact integrals on a fine log grid
def grid(w,xi,eta):
    r=np.concatenate([-10**np.linspace(-9,0.5,4000)[::-1],10**np.linspace(-9,0.5,4000)])
    g=np.concatenate([w*r*1e1,xi+eta*r*1e1,xi+r,r]); g=np.unique(np.clip(g,-1,1)); return g
res=[]
for t in range(300):
    w=10**rng.uniform(-6,-1.3); nh=rng.integers(1,40); cen=rng.choice([-1,1],nh)*10**rng.uniform(-6,0,nh); om=10**rng.uniform(-4,-2)
    wid=np.abs(cen)*om*rng.random(nh); val=rng.random(nh)*rng.choice([0,1],nh)
    ed=lambda x:np.where(np.abs(x)<=1,1.,0.)
    def b(x):
        y=np.ones_like(x)
        for cc,ww,vv in zip(cen,wid,val): y=np.where(np.abs(x-cc)<ww,vv,y)
        return y
    # omega(h)
    rr=10**np.linspace(-7,0,300); omh=max(sum((1-vv)*max(0,min(cc+ww,r)-max(cc-ww,-r)) for cc,ww,vv in zip(cen,wid,val))/(2*r) for r in rr)
    if omh>0.01 or omh==0: continue
    for u in range(12):
        k=rng.integers(nh)
        xi=cen[k]+wid[k]*rng.uniform(-1.5,1.5) if u%2 else rng.choice([-1,1])*10**rng.uniform(-6,.5)
        eta=10**rng.uniform(-9,.5); zeta=xi+1j*eta
        g=np.unique(np.concatenate([grid(w,xi,eta),np.clip(cen-wid,-1,1),np.clip(cen+wid,-1,1)]))
        m=(g[1:]+g[:-1])/2; bb=b(m)
        # exact cell integrals of 1/((v-iw)(v-zeta)) and 1/|v-zeta|^2
        F=lambda p:np.log((g[1:]-p)/(g[:-1]-p))
        Phi=np.sum(bb*(F(zeta)-F(1j*w)))/(zeta-1j*w); D=np.sum(bb*(np.arctan((g[1:]-xi)/eta)-np.arctan((g[:-1]-xi)/eta)))/eta
        Zw=np.sum(bb*(np.arctan(g[1:]/w)-np.arctan(g[:-1]/w)))/np.pi
        res.append((w/np.pi/Zw*abs(Phi)**2/D)/(omh+np.sqrt(w)))
print("(c) Lemma 3.3: max of ratio/(omega+(w/h)^(1/2)) over %d cases = %.2f"%(len(res),max(res)))
