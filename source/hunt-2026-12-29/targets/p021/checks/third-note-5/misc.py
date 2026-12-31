import mpmath as mp, random, math, numpy as np
mp.mp.dps=60
lam=lambda l: mp.sqrt(mp.log(l+2))
# (2.11) in high precision
mx=0
for j in list(range(2,40))+[100,200]:
    for i in range(1,j):
        s=mp.mpf(0)
        for l in range(j+1,j+80):
            b=2*mp.pi*mp.mpf(2)**(j-l); a=b*mp.mpf(2)**(i-j)
            s+=lam(l)*((1-mp.cos(a))*(1-mp.cos(b))+mp.sin(a)*mp.sin(b))
        mx=max(mx,abs(s)/(lam(j)*mp.mpf(2)**(i-j)))
print('(2.11): max ratio',mp.nstr(mx,6))

# Fournier recursion in 2.10 (iv)
rng=np.random.default_rng(3)
worst=0; err=0
for trial in range(200):
    k=int(rng.integers(2,9)); c=rng.normal(size=k)+1j*rng.normal(size=k); c/=np.linalg.norm(c)
    G=2**(k+4); z=np.exp(2j*np.pi*np.arange(G)/G)
    f=np.zeros(G,complex); g=np.ones(G,complex)
    for i in range(1,k+1):
        f,g=f+np.conj(c[i-1])*z**(2**i)*g, g-c[i-1]*z**(-2**i)*f
    F=np.fft.fft(f)/G
    idx=[2**j for j in range(1,k+1)]
    err=max(err,np.abs(F[idx]-np.conj(c)).max(),np.abs(F[2**k+1:]).max(),abs(F[0]))
    P=np.prod(1+np.abs(c)**2)
    err=max(err,np.abs(np.abs(f)**2+np.abs(g)**2-P).max())
    worst=max(worst,np.abs(f).max())
print('Fournier: max |F| %.4f <= sqrt(e)=%.4f; max error of coefficients/identity %.2e'%(worst,math.sqrt(math.e),err))

# Hypercontractivity on H_n, p=1+exp(-4u)
def nun(n,u):
    q=2**n; m=np.arange(q)
    s=np.zeros(q)
    for l in range(1,n+1): s+=1-np.cos(2*np.pi*m/2.0**l)
    return np.exp(-u*s)
w=0
for n in (1,2,3,5,8):
    for u in (.05,.2,.5,1.,2.):
        p=1+math.exp(-4*u); mult=nun(n,u)
        for t in range(400):
            kind=t%4; q=2**n
            if kind==0: f=rng.normal(size=q)+1j*rng.normal(size=q)
            elif kind==1: f=(rng.random(q)<rng.random()).astype(float)
            elif kind==2: f=np.zeros(q); f[rng.integers(q)]=1; f=f+rng.random()*0.3
            else: f=1+0.05*rng.normal(size=q)
            Tf=np.fft.ifft(np.fft.fft(f)*mult)
            a=math.sqrt((np.abs(Tf)**2).mean()); b=((np.abs(f)**p).mean())**(1/p)
            if b>0: w=max(w,a/b)
print('hypercontractivity: max ratio ||nu_n*f||_2/||f||_p = %.12f'%w)

# Section 4 item 5: psi=sum_i (1-cos(2 pi n 2^{-i^2}))
def psi5(n): return sum(1-np.cos(2*np.pi*np.mod(n,2**(i*i))/2.0**(i*i)) for i in range(1,8))
for J in (9,16,25,36):
    n=np.array([random.getrandbits(J) for _ in range(20000)],dtype=np.int64)
    v=psi5(n); print('item 5: J=%d, share of n<2^J with psi<=2: %.4f, mean of (1+psi)^-2: %.4f'%(J,(v<=2).mean(),(1/(1+v)**2).mean()))
print('item 5: psi(2^{s^2} l), l=1..5:',[['%.4f'%float(sum(1-mp.cos(2*mp.pi*mp.mpf(2)**(s*s-i*i)*l) for i in range(s+1,s+12))) for l in range(1,6)] for s in (1,2,3,4)])

# Remark 2.5: rho_j=2^{j+1}: (C) with N0=a q_j, N=q_{j+1}, but not with N0=0
rho=[2**(j+1) for j in range(0,14)]  # rho_1=4,...
rho=[2**(j) for j in range(1,15)]
q=[1]
for r in rho: q.append(q[-1]*r)
def psi25(n):
    s=0.0
    for j in range(1,15):
        s+=rho[j-1]**2*(1-math.cos(2*math.pi*((n%q[j])/q[j])))
    return s
def osc(v): return (max(v)-min(v))/(max(v)+min(v))
k=4
for a in (1,3,10,30):
    j=9; print('Remark 2.5: N0=%d q_j, N=q_{j+1}: rel. oscillation (k=4) %.4f'%(a,osc([psi25(a*q[j]+q[j+1]*l) for l in range(1,k+1)])))
best=9
for t in range(200000):
    N=random.randrange(1,2**random.randint(1,40))
    best=min(best,osc([psi25(N*l) for l in range(1,k+1)]))
print('Remark 2.5: best rel. oscillation with N0=0 over 200000 random N: %.4f; min psi over n<=20000: %.3f'%(best,min(psi25(n) for n in range(1,20001))))
