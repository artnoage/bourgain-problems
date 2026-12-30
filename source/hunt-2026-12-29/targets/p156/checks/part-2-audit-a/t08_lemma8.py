# Lemma 8: number of zeros of v(.,y)-e in |Im x|<=rho_1 and the lower bound, for several v (trigonometric polynomials)
import numpy as np
rng=np.random.default_rng(3)
def cos2(x): return np.cos(2*np.pi*x)
def sin2(x): return np.sin(2*np.pi*x)
# v given as dict {(m,n):coef}
def mk(terms):
    d={}
    for (m,n),c in terms.items():
        d[(m,n)]=d.get((m,n),0)+c/2; d[(-m,-n)]=d.get((-m,-n),0)+np.conj(c)/2
    return d
def mul(a,b):
    d={}
    for k,c in a.items():
        for l,e in b.items():
            q=(k[0]+l[0],k[1]+l[1]); d[q]=d.get(q,0)+c*e
    return d
V={}
V['cos+0.5cos']=mk({(1,0):1,(0,1):0.5})
V['(cos+0.5cos)^2']=mul(V['cos+0.5cos'],V['cos+0.5cos'])
V['sin*sin']=mul(mk({(1,0):-1j}),mk({(0,1):-1j}))
V['cos+cos+cos(x+y)']=mk({(1,0):1,(0,1):1,(1,1):1})
V['(2-cos-0.5cos-.5)^2 deg.min']=mul({**{k:-c for k,c in V['cos+0.5cos'].items()},(0,0):1.5},{**{k:-c for k,c in V['cos+0.5cos'].items()},(0,0):1.5})
def roots(d,e,y):
    ms=[k[0] for k in d]; m0=min(ms); M=max(ms)-m0
    c=np.zeros(M+1,complex)
    for (m,n),a in d.items(): c[m-m0]+=a*np.exp(2j*np.pi*n*y)
    c[-m0]-=e
    # polynomial in w=e(x)
    p=np.trim_zeros(np.where(np.abs(c)<1e-14,0,c),'b')
    r=np.roots(p[::-1]) if len(p)>1 else np.array([])
    r=r[np.abs(r)>1e-300]
    x=np.log(r)/(2j*np.pi)
    return x
def val(d,x,y): return sum(a*np.exp(2j*np.pi*(k[0]*x+k[1]*y)) for k,a in d.items())
rho1=0.3
for name,d in V.items():
    vmin,vmax=1e9,-1e9
    g=np.linspace(0,1,81)
    vv=np.real(val(d,g[:,None],g[None,:])); vmin,vmax=vv.min(),vv.max()
    for (lab,K) in (('all levels',(vmin,vmax)),):
        Mmax=0; ratio=np.inf; 
        for it in range(6000):
            e=rng.uniform(*K) if rng.random()<0.7 else rng.choice([vmin,vmax])
            if name=='sin*sin' and abs(e)<0.05: continue
            if name=='cos+cos+cos(x+y)' and abs(e+1)<0.05: continue
            y=rng.random() if rng.random()<0.7 else rng.choice([0,0.25,0.5,0.75])+10.0**rng.uniform(-8,-1)
            z=roots(d,e,y); zin=z[np.abs(z.imag)<=rho1]
            Mmax=max(Mmax,len(zin))
            xs=rng.random(40)+1j*rng.uniform(-rho1/2,rho1/2,40)
            if len(zin): xs=np.concatenate([xs,(zin[rng.integers(len(zin),size=20)]+10.0**rng.uniform(-6,-1,20)*np.exp(2j*np.pi*rng.random(20)))])
            xs=xs[np.abs(xs.imag)<=rho1/2]
            f=np.abs(val(d,xs,y)-e)
            if len(zin):
                dd=xs[:,None]-zin[None,:]; dd=np.abs(dd-np.round(dd.real)); mind=np.minimum(1,dd.min(axis=1))
            else: mind=np.ones(len(xs))
            M=4 if len(d)>0 else 1
            q=f/np.minimum(1,mind**4)
            q=q[mind>1e-3]
            if len(q): ratio=min(ratio,q.min())
        print(f"{name:28s} levels [{vmin:.3f},{vmax:.3f}]  max number of zeros {Mmax}, min |v-e|/min(1,dist^4) = {ratio:.3g}")
