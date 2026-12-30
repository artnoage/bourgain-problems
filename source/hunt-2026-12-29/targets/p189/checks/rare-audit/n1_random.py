"""Random test of (N1) and (N2) of Section 1.2 (own program; evidence only).
Polynomials F = sum F_ab u^a ubar^b on m sites; norm = (1/rho) sup |grad ceil F| on |z|<=rho, z>=0."""
import numpy as np, itertools, sys
rng=np.random.default_rng(12345)
def rnd_poly(m,dmin,dmax,terms):
    P={}
    for _ in range(terms):
        d=rng.integers(dmin,dmax+1)
        a=[0]*(2*m)
        for _ in range(d): a[rng.integers(2*m)]+=1
        P[tuple(a)]=P.get(tuple(a),0)+complex(rng.normal(),rng.normal())
    return P
def bracket(F,G,m):
    # {F,G} = -i sum_x (F_u G_ubar - F_ubar G_u)
    R={}
    for a,c in F.items():
        for b,e in G.items():
            for x in range(m):
                for (i,j,s) in ((x,m+x,1),(m+x,x,-1)):
                    if a[i] and b[j]:
                        k=[p+q for p,q in zip(a,b)]; k[i]-=1; k[j]-=1
                        k=tuple(k); R[k]=R.get(k,0)-1j*s*a[i]*b[j]*c*e
    return {k:v for k,v in R.items() if abs(v)>1e-14}
def ceil(F,m):
    D={}
    for a,c in F.items():
        k=tuple(a[x]+a[m+x] for x in range(m)); D[k]=D.get(k,0)+abs(c)
    E=np.array(list(D.keys()),float).reshape(-1,m); C=np.array(list(D.values()))
    return E,C
def grad(E,C,z):
    # z >= 0 (m,), gradient of sum C z^E
    out=np.zeros(len(z))
    for x in range(len(z)):
        mask=E[:,x]>0
        EE=E[mask].copy(); c=C[mask]*EE[:,x]; EE[:,x]-=1
        out[x]=np.sum(c*np.prod(z**EE,axis=1))
    return out
def norm(F,m,rho,starts=24,it=60):
    if not F: return 0.0
    E,C=ceil(F,m); best=0
    for s in range(starts):
        z=np.abs(rng.normal(size=m)) if s else np.ones(m)
        z*=rho/np.linalg.norm(z)
        val=np.linalg.norm(grad(E,C,z))
        step=0.5
        for _ in range(it):
            h=1e-6*rho; g=np.zeros(m)
            for x in range(m):
                w=z.copy(); w[x]+=h; g[x]=(np.linalg.norm(grad(E,C,w))-val)/h
            if np.linalg.norm(g)==0: break
            w=np.maximum(z+step*rho*g/np.linalg.norm(g),0); w*=rho/np.linalg.norm(w)
            v=np.linalg.norm(grad(E,C,w))
            if v>val: z,val=w,v
            else:
                step*=0.5
                if step<1e-4: break
        best=max(best,val)
    return best/rho
def evalp(F,u,m):
    U=np.concatenate([u,np.conj(u)]); return sum(c*np.prod(U**np.array(a)) for a,c in F.items())
worst=0; worst2=0
for trial in range(300):
    m=int(rng.integers(1,4)); rho=float(rng.uniform(0.3,2))
    F=rnd_poly(m,2,int(rng.integers(2,7)),int(rng.integers(1,6))); G=rnd_poly(m,2,int(rng.integers(2,7)),int(rng.integers(1,6)))
    dF=max(sum(a) for a in F); dG=max(sum(a) for a in G)
    B=bracket(F,G,m)
    nF,nG,nB=norm(F,m,rho),norm(G,m,rho),norm(B,m,rho)
    worst=max(worst,nB/(np.e*(dF+dG-2)*nF*nG))
    for _ in range(20):
        u=rng.normal(size=m)+1j*rng.normal(size=m); u*=rho*rng.uniform(0,1)/np.linalg.norm(u)
        worst2=max(worst2,abs(evalp(F,u,m))/(0.5*nF*np.linalg.norm(u)**2))
print("max ratio in (N1):",round(worst,4)," max ratio in (N2):",round(worst2,4)," (both must be <= 1)")
