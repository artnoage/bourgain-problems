# adversarial search for flat resonances E_a(x)+tau E_a'(sx+c)-lam e ~ 0 on a set of x of large measure
import numpy as np, time
rng=np.random.default_rng(5)
om=(np.sqrt(5)-1)/2; lam=60.
pots={
 'cos':        (lambda x:np.cos(2*np.pi*x), {1:[(1,0.5),(-1,0.5)],-1:[(1,0.0),(-1,0.0)]}),
 'near half-period':(lambda x:(np.cos(4*np.pi*x)+0.2*np.cos(2*np.pi*x))/1.2, {1:[],-1:[(1,0.0),(-1,0.0)]}),
 'type I only':(lambda x:0.5*(np.sin(2*np.pi*x)+np.sin(4*np.pi*x)), {1:[(-1,0.0)],-1:[(1,0.0)]}),
 'no symmetry':(lambda x:0.5*(np.cos(2*np.pi*x)+0.7*np.sin(4*np.pi*x+0.4)), {1:[],-1:[(1,0.0)]}),
}
m=6; J=np.arange(-m,m+1); n=len(J)
def ev(v,x):
    x=np.asarray(x); H=np.zeros((len(x),n,n)); i=np.arange(n)
    H[:,i,i]=lam*v(x[:,None]+J[None,:]*om); H[:,i[:-1],i[1:]]=1; H[:,i[1:],i[:-1]]=1
    return np.linalg.eigvalsh(H)
def nrm(t): t=np.asarray(t); return np.abs(t-np.round(t))
def eps_min(sym,tau,s,c,e):
    # min over j,k in J of eps_tau(s,c+k om-s(j om-n),e), n with j om-n in [0,1) (x0=0)
    best=1.0
    jj=(J*om)%1.0
    for (s0,c0) in sym[tau]:
        d=nrm(c+J[:,None]*om-s*jj[None,:]-c0).min()
        best=min(best,max(abs(s-s0),d,abs(e)))
    return best
xs=np.linspace(0,1,401)[:-1]+0.00123
t0=time.time()
for name,(v,sym) in pots.items():
    E1=ev(v,xs)
    for tau in (1,-1):
        worst=[]
        for trial in range(1500):
            typ=trial%5
            if typ==0: s,c,e=rng.uniform(-2,2),rng.uniform(0,1),rng.uniform(-2,2)
            elif typ==1: s,c,e=0.0,rng.uniform(0,1),rng.uniform(-2,2)
            elif typ==2: s,c,e=rng.choice([1.,-1.]),rng.uniform(0,1),rng.choice([0.,rng.uniform(-.1,.1)])
            elif typ==3: s,c,e=rng.choice([1.,-1.])*(1+rng.choice([-1,1])*10.**rng.uniform(-3,-1)),rng.uniform(0,1),rng.choice([0.,10.**rng.uniform(-3,-1)])
            else:        s,c,e=rng.choice([1.,-1.]),rng.uniform(0,1),0.0
            E2=ev(v,s*xs+c)
            D=np.abs(E1[:,:,None]+tau*E2[:,None,:]-lam*e).min(axis=(1,2))/lam
            ep=eps_min(sym,tau,s,c,e)
            # normalised: fraction of x with D <= sigma*eps
            r=[np.mean(D<=sg*ep) for sg in (1e-1,1e-2,1e-3)]
            worst.append((r[1],r[0],r[2],ep,s,c,e))
        w=np.array(worst)
        print(f"{name:18s} tau={tau:+d}: sup measure of |E+tauE'-lam e|<=sigma*eps*lam: sigma=1e-1: {w[:,1].max():.3f}  1e-2: {w[:,0].max():.3f}  1e-3: {w[:,2].max():.4f};  argmax(1e-2) eps={w[w[:,0].argmax(),3]:.2e} s={w[w[:,0].argmax(),4]:.4f} c={w[w[:,0].argmax(),5]:.4f} e={w[w[:,0].argmax(),6]:.4f}")
print('time',time.time()-t0)
