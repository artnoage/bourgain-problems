"""Second reader, Section 2.  Test of (2.1):  E sum_chi |f_chi^>|^4 <= exp(F_A(theta_1^2)+theta_1^4|A|/4-4k)  by Monte Carlo over (eps,omega).
R^{(j)}(x)=e_j(theta eps_a h_a(x)) (elementary symmetric polynomials) on a grid with M>2 sum|a| points, so that the FFT gives exact coefficients."""
import numpy as np, math
rng=np.random.default_rng(3)
def FA(A,tau,M):
    x=2*np.pi*np.arange(M)/M; F=np.zeros(M); np.add.at(F,A%M,1.0); return math.log(np.exp(tau*np.fft.fft(F).real).mean())
def test(name,A,th1,ks,N=60):
    A=np.array(sorted(A)); th=th1/(math.sqrt(3)*math.e); M=1<<int(math.ceil(math.log2(2*A.sum()+2)))
    x=2*np.pi*np.arange(M)/M; kmax=max(ks); acc={k:0.0 for k in ks}; mx={k:0.0 for k in ks}
    for _ in range(N):
        om=rng.random(len(A))*2*np.pi; ep=rng.choice([-1.0,1.0],len(A))
        e=np.zeros((kmax+1,M)); e[0]=1; full=np.ones(M)
        for a,o,s in zip(A,om,ep):
            h=th*s*np.cos(a*x+o); full*=1+h
            for j in range(kmax,0,-1): e[j]+=h*e[j-1]
        c=np.cumsum(e,axis=0)
        for k in ks:
            f=np.fft.fft(full-c[k])/M; v=(np.abs(f)**4).sum(); acc[k]+=v/N; mx[k]=max(mx[k],np.abs(f).max())
    F=FA(A,th1**2,1<<16 if A.max()<8000 else 1<<18)
    out=[]
    good=True
    for k in ks:
        b=math.exp(F+th1**4*len(A)/4-4*k); good&=acc[k]<=b; out.append(f'k={k}: {acc[k]:.3g} <= {b:.3g}')
    print(f'{name:28s} |A|={len(A)} th1={th1} F_A(th1^2)={F:.3f}: '+'; '.join(out)+f'  {good}')
    return good
ok=True
for th1 in (0.5,0.9,0.99):
    ok&=test('[1,24]',range(1,25),th1,(0,1,2,3))
    ok&=test('[1,60]',range(1,61),th1,(0,1,2,3))
    ok&=test('odd numbers <=79',range(1,80,2),th1,(0,1,2,3))
    ok&=test('random in (45,2000]',rng.choice(np.arange(46,2001),40,replace=False),th1,(0,1,2,3),30)
    ok&=test('3 blocks of 12',[c+i for c in (100,700,1500) for i in range(12)],th1,(0,1,2,3),30)
    ok&=test('powers of 2',[2**i for i in range(15)],th1,(0,1,2,3))
print('all (2.1):',ok)
