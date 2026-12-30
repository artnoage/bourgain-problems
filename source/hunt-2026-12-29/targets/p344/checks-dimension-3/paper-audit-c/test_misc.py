"""Cheap attacks on (B.22), Lemma 5.4 (weighted orthogonality) and on the balance (B.30)."""
import numpy as np
rng=np.random.default_rng(11)
# (B.22): |e^b-1|^2+sum_i int_0^1|e^{b+i s X_i}-1|^2 ds >= c min(1,sum X_i^2), b=(a/2) sum X_i
worst=9
for r in (1,2):
    for a in np.linspace(0.51,1.99,7):
        if r==2 and a>=1: continue
        for scale in (1e-3,1e-2,.1,1,3,10,30):
            X=rng.normal(size=(20000,r))*scale
            if r==2:  # include cancelling directions b=0
                X[:5000,1]=-X[:5000,0]*(1+1e-3*rng.normal(size=5000))
            b=a/2*X.sum(1)
            val=(np.exp(b)-1)**2
            for i in range(r):
                x=X[:,i]
                # int_0^1 4 sin^2(s x/2) ds = 2(1-sin x/x)
                sinc=np.where(np.abs(x)<1e-4,1-x**2/6,np.sin(x)/np.where(x==0,1,x))
                val+=(np.exp(b)-1)**2+np.exp(b)*2*(1-sinc)
            ratio=val/np.minimum(1,(X**2).sum(1))
            worst=min(worst,ratio.min())
print('(B.22) smallest quotient: %.4f'%worst)
# (B.30): random numbers m+,m-,E+,E-,mA in the retained class
bad=0
for _ in range(200000):
    Y=10**rng.uniform(0,3); al=10**rng.uniform(-3,0)
    mA=1; mp=rng.uniform(al,1)*mA; mm=min(mA,10**rng.uniform(-6,0)); Ep=10**rng.uniform(-6,6)
    Xx=mm/mA*Ep; Em=Xx*Y**rng.uniform(-1,1)
    ok=(Em/mm<=Y*Ep/mp*(1+1e-9)) and (mm/mp*Ep<=Y/al*Em*(1+1e-9)) and (mm<=mp/al*(1+1e-9))
    bad+= not ok
print('(B.30) violations:',bad)
# Lemma 5.4 in a model: 1D frequency, K_A = projections to intervals with overlap function
# int S^{q-2}|sum K_A d_A|^2 <= C sum Y_A^{1-q} int a_A^{q-2}|d_A|^2 ; test on Z_N with random and structured data
N=2048
def test(q,nA,over):
    # nA parents; frequency supports: each frequency sees 'over' parents, with sum of Y over them <=1
    freq=np.fft.fftfreq(N,1/N)
    supp=np.zeros((nA,N),bool)
    for A in range(nA):
        c=(A//over)*(N//((nA//over)+1)); supp[A,c:c+N//((nA//over)+1)]=True
    Y=np.zeros(nA)
    for g in range(0,nA,over):
        w=2.0**rng.uniform(-12,0,over); Y[g:g+over]=w/w.sum()
    # smooth kernels: multiplier 1 on supp smoothed by Fejer -> use L1-bounded kernels
    f=np.zeros((nA,N),complex); a=np.zeros((nA,N))
    for A in range(nA):
        # windows: two random functions with |U|^2 of very different sizes at random places
        env=np.zeros(N)
        for _ in range(3):
            c=rng.integers(N);w=2**rng.uniform(0,9);h=2**rng.uniform(-8,8)
            env+=h*np.exp(-((np.arange(N)-c+N//2)%N-N//2)**2/(2*w*w))
        env*=np.sqrt(Y[A]) if rng.random()<.5 else 1
        U=env*np.exp(1j*rng.uniform(0,2*np.pi)); V=env[::1]*(rng.random()+.1)
        a[A]=np.abs(U)**2+np.abs(V)**2
        f[A]=U*np.conj(V)*np.exp(2j*np.pi*np.arange(N)*(np.flatnonzero(supp[A])[0]+8)/N)
    # kernel: triangle multiplier (L1 norm 1) centred in the band
    T=np.zeros(N,complex); S=np.full(N,1e-12)
    for A in range(nA):
        idx=np.flatnonzero(supp[A]); L=len(idx); m=np.zeros(N); 
        tri=np.clip(1-np.abs(np.arange(L)-min(8,L//2))/ (L//2),0,1); m[idx]=tri
        T+=np.fft.ifft(np.fft.fft(f[A])*m)
        k=np.abs(np.fft.ifft(m)); S+=np.real(np.fft.ifft(np.fft.fft(k)*np.fft.fft(a[A])))
    S=np.maximum(S,1e-12)
    lhs=(S**(q-2)*np.abs(T)**2).sum()
    rhs=sum(Y[A]**(1-q)*(np.maximum(a[A],1e-300)**(q-2)*np.abs(f[A])**2).sum() for A in range(nA))
    return lhs/rhs
w=0
for q in (1.05,1.3,1.6,1.9,1.98):
    m=max(test(q,nA,ov) for nA in (4,8,16,32) for ov in (1,2,4) for _ in range(12))
    cq=np.pi/np.sin(np.pi*(q-1))
    print('Lemma 5.4 model q=%.2f: sup lhs/rhs = %.3f (c_q=%.2f, cancels)'%(q,m,cq)); w=max(w,m)
