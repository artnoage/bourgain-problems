# Lemma 5.4 (weighted orthogonality) in an abstract finite model, and a toy version of the sum over scales (Lemma 6.1).
# Model for Lemma 5.4: periodic functions on Z_n; K_A real multipliers with L_A=|K_A|; Y_A with sum_{A: \hat K_A(xi)!=0} Y_A <= C1.
import numpy as np
rng=np.random.default_rng(11)
def run(n,m,q):
    # multipliers: bumps with overlapping supports
    freqs=np.fft.fftfreq(n)*n
    KA=[]
    for a in range(m):
        c=rng.integers(-n//3,n//3); w=rng.integers(2,n//4)
        f=np.exp(-((freqs-c)/w)**2); f[np.abs(freqs-c)>1.5*w]=0
        KA.append(f)
    KA=np.array(KA)
    Y=10**rng.uniform(-3,0,size=m)
    C1=max((Y*(np.abs(KA[:,k])>0)).sum() for k in range(n))
    Y=Y/C1
    k=np.fft.ifft(KA,axis=1); L=np.abs(k); L1=L.sum(axis=1).max()
    # a_A >=0 arbitrary, d_A with |d_A|<=a_A
    aA=np.exp(rng.normal(size=(m,n))*rng.uniform(0,4))*10**rng.uniform(-3,3,size=(m,1))
    d=aA*np.exp(2j*np.pi*rng.random((m,n)))*rng.random((m,n))
    if rng.random()<0.5: d=aA*np.exp(2j*np.pi*np.outer(-np.array([freqs[np.argmax(KA[a])] for a in range(m)]),np.arange(n))/n*(-1))
    conv=lambda ker,f: np.fft.ifft(np.fft.fft(ker)*np.fft.fft(f))
    T=sum(np.fft.ifft(KA[a]*np.fft.fft(d[a])) for a in range(m))
    Sig=sum(conv(L[a],aA[a]).real for a in range(m))
    lhs=(Sig**(q-2)*np.abs(T)**2).sum()
    rhs=(Y[:,None]**(1-q)*aA**(q-2)*np.abs(d)**2).sum()
    return lhs/rhs, L1
w=0
for t in range(20000):
    q=rng.uniform(1.02,1.98); r,L1=run(64,rng.integers(1,12),q); w=max(w,r/(2*max(1,L1)))
print('Lemma 5.4, abstract model: max LHS/(2 max(1,||L_A||_1) RHS) = %.3f (proof gives <=1)'%w)
