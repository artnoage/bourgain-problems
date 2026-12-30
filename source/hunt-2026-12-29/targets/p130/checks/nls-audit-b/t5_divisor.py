# Lemma 4.4(b): P(|l.omega(v)|<=chi) <= 2 chi/min_{supp l} b_j  for omega_j = v_j+zeta_j(v), sum_i sup|d_i zeta_j|<=1/2.
import numpy as np
rng=np.random.default_rng(1)
mx=0
for trial in range(300):
    d=rng.integers(1,6)
    b=2.0**(-rng.integers(0,6,size=d))
    ctr=rng.uniform(-3,3,size=d)
    n=400000
    v=ctr+b*rng.uniform(-1,1,size=(n,d))
    # zeta_j = sum_i c_{ji} * phi(v_i-type argument), |phi'|<=1, sum_i |c_ji|<=1/2
    A=rng.dirichlet(np.ones(d),size=d)*0.5*rng.choice([-1,1],size=(d,d))
    mode=rng.integers(0,3)
    if mode==0: A=-0.5*np.eye(d)                   # extremal: frequencies move at half speed
    kind=rng.integers(0,2)
    x=v-ctr
    if kind==0 or mode==0: om=v+x@A.T
    else:
        f=rng.uniform(1,20)/b
        om=v+(np.sin(x*f)/f)@A.T
    l=rng.integers(-4,5,size=d)
    if not l.any(): continue
    # shift so that a typical value is resonant
    val=om@l; val=val-val[rng.integers(0,n)]
    supp=l!=0
    chi=10.0**rng.uniform(-3,0)*b[supp].min()
    p=np.mean(np.abs(val)<=chi); bound=2*chi/b[supp].min()
    r=(p-4*np.sqrt(p/n))/bound
    if r>mx: mx=r; best=(l,b,mode,kind,p,bound)
    if r>1: print("VIOLATION",l,b,p,bound)
print("max ratio (after subtracting 4 std. errors)",mx,best)
