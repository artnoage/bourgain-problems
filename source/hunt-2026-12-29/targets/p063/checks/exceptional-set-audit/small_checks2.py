import numpy as np
for n,mult,p,res in [(4,2,5,1),(4,8,5,1),(4,8,5,0),(4,32,5,1),(4,32,5,0),(6,20,7,1)]:
    q=n*mult; D=2; M=q*p*D*(1 if res else p); ar=np.arange(M); y=ar
    V=(np.arange(p)**2)%p; lam=np.exp(2j*np.pi*V/p); G=lam-lam.mean(); gy=G[(y*q*p//M)%p]
    c=y*n//M; w=np.array([1.,-.5,2.,1.,.3,1.2])[:n][c]; w=w/np.sqrt((w**2).mean())
    b=(c*c%n)*(M//q) if res else ((c*c%p)*(M//(q*p))+(c*3%n)*(M//q)); b=b%M
    R=np.array([(np.roll(gy,-s)*gy.conj()).mean() for s in range(M)])
    qz=(ar*q%M)/M; g=(qz<1/(D*p)-1e-12)*1.; f=(abs((qz+.5)%1-.5)<=2/p+1e-12)*1.
    f=f/np.sqrt((f**2).mean()); g=g/np.sqrt((g**2).mean()); Rh=np.fft.fft(R); T2=Mn=0
    for xx in range(M):
        z=(xx+y)%M; Az=np.zeros(M,complex); Az[z]=w*f[(z+b)%M]*g[z]
        T2+=abs((Az[z]*gy).mean())**2/M; Mn+=(abs(np.fft.ifft(Az))**2*Rh).sum().real/M/M
    print(f'n={n} q={q} p={p} {"resonant" if res else "spread  "}: ||T(f,g)||^2={T2:.5f}  M={Mn:.5f}  |diff|={abs(T2-Mn):.5f} <= {10*np.sqrt(2*n/q):.3f}')
