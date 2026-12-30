import numpy as np
# (3.1): sup over step functions of int_{|xi|>=A}|s^|^2/||s||^2 = sup_{x in [0,1)} sum_{|x+j|>=A/n} sin^2(pi x)/(pi(x+j))^2 ; claim <= n/A for A>=n
x=np.linspace(0,1,4001)[:-1]; j=np.arange(-20000,20001)
for R in [1,1.3,1.5,2,2.5,3.7,5,10,20.5,50]:
    best=0
    for a in x[::8]:
        t=a+j; m=abs(t)>=R; best=max(best,(np.sin(np.pi*a)**2/(np.pi*t[m])**2).sum())
    print(f'(3.1) A/n={R:5}: exact operator norm^2={best:.4f} <= n/A={1/R:.4f} : {best<=1/R}')
# second derivation of Lemma 7: | ||T||^2 - M | <= 10 (2n/q)^{1/2} ||w||^2 on the circle Z_M, M_ = E_x sum sum A_x(z) conj A_x(z') R(q(z-z'))
rng=np.random.default_rng(0)
for n,mult,p in [(4,2,5),(4,8,5),(4,32,5),(6,20,7)]:
    q=n*mult; M=q*p*2; ar=np.arange(M); V=(np.arange(p)**2)%p; lam=np.exp(2j*np.pi*V/p); G=(lam-lam.mean())
    y=ar; gy=G[(y*q*p//M)%p]; b=rng.integers(0,M,n)[y*n//M]; w=rng.normal(size=n)[y*n//M]; w=w/np.sqrt((w**2).mean())
    worst=0
    R=np.array([(np.roll(gy,-s)*gy.conj()).mean() for s in range(M)])      # R(q s/M)
    for _ in range(5):
        f=rng.normal(size=M)+1j*rng.normal(size=M); g=rng.normal(size=M)+1j*rng.normal(size=M); f/=np.sqrt((abs(f)**2).mean()); g/=np.sqrt((abs(g)**2).mean())
        T2=0;Mn=0
        for xx in range(0,M):
            z=(xx+y)%M; Az=np.zeros(M,complex); Az[z]=w*f[(z+b)%M]*g[z]
            T2+=abs((Az[z]*gy).mean())**2
            F=np.fft.fft(Az); Mn+=((abs(F)**2)*np.fft.fft(R).conj()).sum().real/M**3 if False else (abs(np.fft.ifft(Az))**2*np.fft.fft(R)).sum().real/M
        worst=max(worst,abs(T2-Mn)/M)
    print(f'Lemma 7, 2nd derivation: n={n} q={q} p={p}: | ||T||^2-M |={worst:.4f} <= {10*np.sqrt(2*n/q):.3f}')
