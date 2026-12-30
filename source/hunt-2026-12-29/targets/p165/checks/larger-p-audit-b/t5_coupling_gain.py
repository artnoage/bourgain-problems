# Numerical test (floating point) of the coupling estimate (2.5): ||Q_N(a w_{N'}) - a Q_N w_{N'}||_{omega_N} <= C max(N,N')^{-gamma2} ||w_{N'}||_{omega_{N'}}
# for rough a (|a(x)-a(y)| <= C|x-y|^{1/2}, no better), weights omega_N = sigma exp(-phi_N) with a phi that uses the full logarithmic modulus.
import numpy as np
rng=np.random.default_rng(11)
Lb=40.0; n=2**17; x=np.linspace(-Lb,Lb,n,endpoint=False); dx=x[1]-x[0]; k=2*np.pi*np.fft.fftfreq(n,d=dx); ft,ift=np.fft.fft,np.fft.ifft
sm=lambda t: np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0)
def rho(z):
    s=np.clip((np.abs(z)-1)*8,0,1); return sm(1-s)/(sm(1-s)+sm(s))
N0=4; Ns=[N0*2**j for j in range(9)]; R=Ns[-1]; k0=0.01*30     # larger kappa_0 than in the text, to see the loss (N'/N)^{k0/2}
Q=lambda N,f: ift((rho(k/N)-(0 if N==N0 else rho(2*k/N)))*ft(f))
# a: Weierstrass type function, Hoelder exponent exactly 1/2
a=sum(2.0**(-j/2)*np.cos(2*np.pi*round(2**j*2*Lb/ (2*np.pi)/4)*x/(2*Lb)+rng.uniform(0,6.28)) for j in range(0,15))
sig=(1+x**2/16**2)**-5.
# phi on a coarse grid: sum of cones -k0 log(1+|x-z|/N0) (extremal for the modulus), then sup-convolution at scale N and mollification
xc=np.linspace(-Lb,Lb,1601); 
def supc(f,N): return (f[None,:]-k0*np.log1p(np.abs(xc[:,None]-xc[None,:])/N)).max(axis=1)
zs=rng.uniform(-Lb,Lb,12); hs=rng.uniform(0,3,12)
phi=np.max([h-k0*np.log1p(np.abs(xc-z)/N0) for z,h in zip(zs,hs)],axis=0)
def weight(N):
    f=supc(phi,N); m=max(int(N/(xc[1]-xc[0])),1); s=np.arange(-m,m+1)/m; q=np.where(np.abs(s)<1,np.exp(-1/np.maximum(1-s*s,1e-9)),0); q/=q.sum()
    return sig*np.exp(-np.interp(x,xc,np.convolve(np.pad(f,m,mode='edge'),q,mode='valid')))
om={N:weight(N) for N in Ns}
nr=lambda f,w: np.sqrt(np.sum(np.abs(f)**2*w)*dx)
print('weights: max over N<=N\' of log(omega_N/omega_N\')/log(N\'/N)/k0 (<=1 up to constants):',max(((np.log(om[N]/om[M])).max()-2)/(k0*np.log(M/N)) for N in Ns for M in Ns if M>N))
M=np.zeros((len(Ns),len(Ns)))
for trial in range(6):
    for j,Np in enumerate(Ns):
        # random wave trains and random phases, also resonant with the modes of a (worst case for high->low)
        f=Q(Np,(rng.normal(size=n)+1j*rng.normal(size=n)))
        if trial%2: f=Q(Np,np.conj(a-a.mean())*np.exp(1j*rng.integers(-N0,N0+1)*np.pi/Lb*x)*(1+0.3*np.cos(x/3)))
        for i,N in enumerate(Ns):
            g=Q(N,a*f)-a*Q(N,f); M[i,j]=max(M[i,j],nr(g,om[N])/nr(f,om[Np]))
E=np.array([[np.log2(M[i,j])+0.5*np.log2(max(Ns[i],Ns[j])) for j in range(len(Ns))] for i in range(len(Ns))])
np.set_printoptions(precision=2,suppress=True,linewidth=160)
print('log2( norm * max(N,N\')^{1/2} ), rows N, columns N\' (bounded above = estimate holds with gain 1/2):'); print(E)
print('max:',E.max(),' operator norm bound constant C with gamma2=0.48:',max(M[i,j]*max(Ns[i],Ns[j])**0.48 for i in range(9) for j in range(9)))
