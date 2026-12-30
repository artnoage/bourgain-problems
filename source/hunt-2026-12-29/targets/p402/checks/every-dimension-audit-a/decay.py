# Observation only (floating point, not a proof): limit measures of reflection groups in disjoint balls of R^3.
# Compares decay of |int exp(i t <xi,x>) dmu| in the direction normal to a plane that carries a subgroup with the mass of slabs.
import numpy as np
def setup(C,r):
    C=np.array(C,float); r=np.array(r,float); D=np.linalg.norm(C[:,None]-C[None],axis=2); N=len(C)
    for i in range(N):
        for j in range(i): assert D[i,j]>r[i]+r[j], (i,j,D[i,j],r[i]+r[j])
    return C,r
def refl(C,r,i,X): V=X-C[i]; n=(V**2).sum(1); return C[i]+r[i]**2*V/n[:,None], r[i]**2/n
def levels(C,r,delta,n):
    N=len(C); X=C.copy(); W=np.ones(N); F=np.arange(N); tot=[]
    for _ in range(n):
        XX=[];WW=[];FF=[]
        for i in range(N):
            m=F!=i; Y,J=refl(C,r,i,X[m]); XX.append(Y); WW.append(W[m]*J**delta); FF.append(np.full(m.sum(),i))
        X=np.concatenate(XX);W=np.concatenate(WW);F=np.concatenate(FF); tot.append(W.sum())
    return X,W,F,tot
def crit(C,r,n=5):
    lo,hi=0.001,3.
    for _ in range(50):
        m=(lo+hi)/2; t=levels(C,r,m,n)[3]
        if t[-1]>t[-2]: lo=m
        else: hi=m
    return m
def measure(C,r,delta,eps):
    # cylinders stopped when the contraction ratio is < eps; weight = conformal mass (mu approximated by level 3 measure at the inner end)
    N=len(C); X0,W0,F0,_=levels(C,r,delta,3); W0=W0/W0.sum()
    pts=[];wts=[]
    # stack of words as (matrix form): store list of letters, apply to base points in blocks
    S=[(np.array([i]),) for i in range(N)]
    # represent word map by p,q,lam,O
    I=np.eye(3)
    st=[(C[i],C[i],r[i]**2,I,i,i) for i in range(N)]
    while st:
        p,q,l,O,f,la=st.pop()
        if l<eps:
            m=F0!=la; V=X0[m]-q; nn=(V**2).sum(1); J=l/nn; w=(W0[m]*J**delta); 
            Y=p+l*(V/nn[:,None])@O.T
            pts.append((Y*w[:,None]).sum(0)/w.sum()); wts.append(w.sum())
        else:
            for j in range(N):
                if j==la: continue
                v=C[j]-q; n=v@v; R=I-2*np.outer(v,v)/n
                # composition g*refl_j : p'=g(c_j), q'=c_j + r_j^2 J(q-c_j), l'=l*r_j^2/n, O'=O R
                st.append((p+l*O@(v/n), C[j]+r[j]**2*(-v)/n, l*r[j]**2/n, O@R, f, j))
    X=np.array(pts);W=np.array(wts); return X,W/W.sum()
def run(name,C,r,sub,eps=2e-7):
    C,r=setup(C,r); d=crit(C,r); ds=crit(C[sub],r[sub],7) if sub is not None else float('nan')
    X,W=measure(C,r,d,eps)
    rng=np.random.default_rng(1)
    print(f'{name}: delta={d:.4f}, delta of subgroup in plane x3=0: {ds:.4f}, atoms {len(X)}')
    U=rng.normal(size=(300,3)); U/=np.linalg.norm(U,axis=1)[:,None]
    rows=[]
    for j in range(2,20,2):
        T=2.0**j; ts=T*np.exp(np.linspace(0,np.log(2),41))
        e3=max(abs((W*np.exp(1j*t*X[:,2])).sum()) for t in ts)
        gen=0
        for u in U:
            s=X@u; gen=max(gen,max(abs((W*np.exp(1j*t*s)).sum()) for t in ts[::20]))
        rho=1/T; slab=W[np.abs(X[:,2])<rho].sum(); ball=max(W[np.linalg.norm(X-X[k],axis=1)<rho].sum() for k in rng.integers(0,len(X),40))
        rows.append((T,e3,gen,slab,ball)); print(f'  T={T:9.0f}  normal dir {e3:.4f}  300 random dirs {gen:.4f}  slab mass |x3|<1/T {slab:.4f}  ball mass(1/T) {ball:.4f}')
    a=np.array(rows); 
    f=lambda c: -np.polyfit(np.log(a[3:,0]),np.log(a[3:,c]+1e-300),1)[0]
    print(f'  fitted exponents: normal {f(1):.3f}, random dirs {f(2):.3f}, slab {f(3):.3f}, ball {f(4):.3f};  delta-delta_sub={d-ds:.3f}')
planar=[[1,0,0],[-0.5,0.87,0],[-0.5,-0.87,0],[0,0,0]]
run('A generic', [[1,0.1,0.3],[-0.6,0.8,-0.2],[-0.4,-0.9,0.5],[0.1,0.0,-0.6]],[.45,.4,.45,.35],None)
run('B planar part + one small ball off the plane', planar+[[0.6,0.6,0.9]],[.5,.5,.5,.3,.12],[0,1,2,3])
run('C planar part + larger ball off the plane', planar+[[0.6,0.6,0.9]],[.5,.5,.5,.3,.5],[0,1,2,3])
