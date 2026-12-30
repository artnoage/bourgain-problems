"""Audit A: random floating point tests of (V3) and of Lemma 3 (a),(d) (ratios must stay bounded). Not a proof."""
import numpy as np, morawetz_identity as mi
rng=np.random.default_rng(3)
N=2**14; Lx=400.0
x=np.arange(N)*Lx/N-Lx/2; h=Lx/N; k=2*np.pi*np.fft.fftfreq(N,d=h)
res={'V3a':1e9,'V3b':1e9,'a':0,'d':0}
for trial in range(4000):
    p=rng.choice([5.0,5.25,5.6,6.0]); d=rng.choice([6.0,12.0,20.0,30.0])
    typ=rng.integers(4); amp=10**rng.uniform(-1.5,0.6)
    kmax=rng.choice([0.2,1.0,3.0,1.0*d,4.0*d]); al=rng.uniform(0,2)
    if kmax>0.45*np.pi/h: kmax=0.45*np.pi/h
    f=np.fft.ifft((np.abs(k)<kmax)*(rng.normal(size=N)+1j*rng.normal(size=N))/(1+np.abs(k))**al)
    f*=amp/np.sqrt(np.mean(abs(f)**2))
    if typ==1: f=f*np.exp(-(x/rng.uniform(0.3,20))**2)
    if typ==2: f=0.1*f+amp*np.exp(-(x/rng.uniform(0.2,3))**2+1j*rng.uniform(-3,3)*x)
    V=f
    P=lambda g: np.fft.ifft(mi.rho(k/d)*np.fft.fft(g))
    v=P(V); vx=np.fft.ifft(1j*k*np.fft.fft(v)); hi=V-v
    F=P(np.abs(V)**(p-1)*V)-np.abs(v)**(p-1)*v
    def on(t): return np.abs(x)<=(0.5+t)*d
    c2=on(2.0)
    # typical terms: any nu, r0 with nu d^2, r0 d >= small numbers; take nu d^2 = 1e-6
    Y=h*np.sum((np.abs(vx)**2+d**2*np.abs(hi)**2+np.abs(V)**(p+1))[c2])+1e-6
    hyp=np.max(np.abs(hi)[on(3.0)])<=1.0      # |P_{>d}V| <= 1 as in (3.2)
    t,tp=1.0,1.25
    nF=np.sqrt(h*np.sum((np.abs(F)**2)[on(t)]))
    if hyp:
        res['d']=max(res['d'],nF/(d**-1*(1+np.max(np.abs(v)[on(tp)])**(p-1))*np.sqrt(Y)))
        res['a']=max(res['a'],h*np.sum((np.abs(vx)**2+np.abs(v)**(p+1))[on(1.75)])/Y)
    m=np.max(np.abs(v)[on(0)])
    if d>=2*m**(-(p-1)/2):
        a=np.abs(v); rx=2*(np.conj(v)*vx).real; s=on(0)
        res['V3a']=min(res['V3a'],h*np.sum((np.abs(vx)**2+a**(p+1))[s])/m**((p+3)/2))
        res['V3b']=min(res['V3b'],h*np.sum((rx**2+a**(p+3))[s])/m**((p+7)/2))
print(res)
