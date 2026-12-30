# Lemma 5: random holomorphic functions on |w|<1; Lemma 6: random smooth functions
import numpy as np, math
rng=np.random.default_rng(5)
viol=0;cnt=0;worst=0;zmax=0
th=np.exp(2j*np.pi*np.arange(4096)/4096)
for it in range(20000):
    nz=rng.integers(1,9); K=10**rng.uniform(2,5)
    # zeros: some within rho/sqrt K, clustered near rho/K, some far
    z=[]
    for _ in range(nz):
        r=10**rng.uniform(-math.log10(K)-3,0.1); z.append(r*np.exp(2j*np.pi*rng.random()))
    z=np.array(z)
    c=rng.normal(size=3)+1j*rng.normal(size=3)
    logf=lambda w: np.sum(np.log(np.abs(np.asarray(w)[...,None]-z)+1e-300),axis=-1)+np.real(c[0]*w+c[1]*np.asarray(w)**2+c[2]*np.asarray(w)**3)
    shift=rng.normal()*3
    M=np.max(logf(th*0.999999))+1e-3+shift; m=float(logf(np.array(0j)))+shift
    a=max(M,-m,1e-3)
    t=2*a*(1+10**rng.uniform(-2,1.5))
    R=math.exp(-(t-2*a)*math.log(K)/(4*a))
    zin=z[np.abs(z)<1/math.sqrt(K)]
    zmax=max(zmax,len(zin)*math.log(K)/(4*a))
    if len(zin)>4*a/math.log(K)*(1+1e-9): viol+=1; print("number of zeros",len(zin),4*a/math.log(K))
    # sample points at |w|<=1/K, many near the zeros, outside all discs of radius R around zeros
    w=[]
    for _ in range(60):
        w.append(10**rng.uniform(-6,0)/K*np.exp(2j*np.pi*rng.random()))
        if len(zin): 
            zz=zin[rng.integers(len(zin))]; w.append(zz+R*(1+10**rng.uniform(-6,1))*np.exp(2j*np.pi*rng.random()))
    w=np.array(w); w=w[np.abs(w)<=1/K]
    if len(zin): w=w[np.min(np.abs(w[:,None]-zin),axis=1)>R] if len(w) else w
    if len(w)==0: continue
    cnt+=1
    f=logf(w)+shift
    worst=max(worst,float(np.max((-t)-f)))
    if np.any(f<=-t-1e-9): viol+=1; print("violation",np.min(f),-t)
print("Lemma 5: cases",cnt,"violations",viol,"max(-t-log|f|) outside discs",worst,"max n log K/(4a)",zmax)
# Lemma 6: explicit constant from the proof: mu <= (2 C(r0) delta/c')^{1/r0}, C(r0)=r0!*(r0+1)*(r0+1)^{r0}*... (Re and Im)
viol=0;worst=0
for it in range(4000):
    r0=rng.integers(1,6); cp=10**rng.uniform(-1,0.3)
    deg=rng.integers(1,9); a=(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1)*(rng.random()<0.5))*10**rng.uniform(-3,0,deg+1)
    p=np.polynomial.Polynomial(a)
    der0=[abs(p.deriv(r)(0)) if r>0 else abs(p(0)) for r in range(r0+1)]
    cp=max(der0)
    if cp<1e-3: continue
    tt=np.linspace(-0.5,0.5,2001)
    Cp=max(1,max(np.max(np.abs((p.deriv(r) if r>0 else p)(tt))) for r in range(r0+2)))
    eta0=min(0.5,cp/(4*Cp)); eta=eta0*rng.uniform(0.2,1)
    t=np.linspace(-eta,eta,200001); f=np.abs(p(t))
    for dl in 10.0**(-rng.uniform(0,10,4)):
        mu=np.mean(f<=dl)*2*eta
        C=math.sqrt(2)*math.factorial(r0)*(r0+1)*(r0+1)**r0
        bd=(2*C*dl/cp)**(1/r0)
        worst=max(worst,mu/bd)
        if mu>bd*(1+1e-6)+2e-5*eta: viol+=1; print("L6",mu,bd,r0)
print("Lemma 6: violations",viol,"max mu/bound",worst)
