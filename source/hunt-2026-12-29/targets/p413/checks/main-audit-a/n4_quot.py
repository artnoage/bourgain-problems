# N4: Lemma 8.1: f/g with zeros pi (g) in [-u*,u*], zeros of f satisfying (8.1) with defect n; sharp constant
import numpy as np
rng=np.random.default_rng(7)
rho=1.0; us=1/64
def check_defect(z,p,n):
    # min over compact J of #z in J - #p in J >= -n ; J=[p_i,p_j]
    p=np.sort(p); z=np.sort(z)
    worst=0
    zl=np.searchsorted(z,p,side='left'); zr=np.searchsorted(z,p,side='right')
    pl=np.searchsorted(p,p,side='left'); pr=np.searchsorted(p,p,side='right')
    # f(i,j)= zr[j]-zl[i]-(pr[j]-pl[i])
    a=zr-pr; b=zl-pl
    # minimise a[j]-b[i], j>=i
    m=np.maximum.accumulate(b)
    return (a-m).min()
def logF(u,z,p): 
    return np.log(np.maximum(abs(u[:,None]-z[None,:]),1e-300)).sum(1)-np.log(np.maximum(abs(u[:,None]-p[None,:]),1e-300)).sum(1)
def gen(P,n,mode):
    if mode==0: p=np.sort(rng.uniform(-us,us,P))
    elif mode==1: p=np.sort(np.repeat(rng.uniform(-us,us,max(1,P//5)),5)[:P])          # multiplicity 5
    elif mode==2: p=np.sort(us*np.sign(rng.uniform(-1,1,P))*rng.uniform(0,1,P)**6)       # clustered at 0
    elif mode==3: p=np.linspace(-us,us,P)
    # zeros of f: take the p-zeros moved by index shifts between -n..n, at random positions between, delete up to n
    q=np.concatenate([p]); s=n
    # f zeros: piecewise shift: index shift function a(i) with total downward variation <= n
    z=[]
    lev=0
    if mode==3:
        # remove n zeros in one cluster
        k=rng.integers(0,P-n); z=np.delete(p,np.arange(k,k+n))
    else:
        cut=np.sort(rng.integers(0,len(p),n)); z=np.delete(p,np.unique(cut))
    z=np.sort(z)
    # move the zeros of f inside gaps of g without changing the order
    zz=[]
    for x in z:
        i=np.searchsorted(p,x,side='right'); hi=p[i] if i<len(p) else us
        zz.append(x+(hi-x)*rng.choice([0,rng.random(),1e-6]))
    return np.array(zz),p
import sys
res={}
for P in (12,60,300,1500):
    for n in (1,3,8):
        cmax=0; nd=0
        for mode in (0,1,2,3):
            for rep in range(6):
                z,p=gen(P,n,mode)
                d=-check_defect(z,p,n)
                nn=max(1,int(d))
                # extra complex zeros of f outside
                ex=rng.uniform(-.5,.5,3)+1j*rng.uniform(-.5,.5,3)
                th=np.linspace(0,2*np.pi,200,endpoint=False)
                full=lambda u: logF(u,np.concatenate([z.astype(complex),ex]),p.astype(complex))
                M=full(0.5*np.exp(1j*th)).max()
                u1=np.concatenate([np.linspace(1/32,1/16,50),-np.linspace(1/32,1/16,50)])+0j
                v=full(u1)
                shift=-(M+v.max())/2   # multiply F by constant to balance
                Xi=max(1,M+shift,-(v.max()+shift))
                # sample points adapted to the zeros
                grid=np.unique(np.concatenate([np.linspace(-1/16,1/16,20001)]+[np.clip(zz+s*np.logspace(-9,-2,60),-1/16,1/16) for zz in z[:400] for s in (-1,1)]))
                mid=(grid[1:]+grid[:-1])/2; wd=np.diff(grid)
                lf=full(mid+0j)+shift
                o=np.argsort(lf); cum=np.cumsum(wd[o]); l=lf[o]
                for K in (1,2,4,6,8):
                    # smallest c with |{F<exp(-cK(Xi+n+1))}| <= (n+2) rho e^-K
                    i=np.searchsorted(cum,(nn+2)*np.exp(-K))
                    c=-l[min(i,len(l)-1)]/(K*(Xi+nn+1)); cmax=max(cmax,c)
                nd=max(nd,nn)
        print('P',P,'n',n,'max defect',nd,' sharp constant c =',round(cmax,3))
