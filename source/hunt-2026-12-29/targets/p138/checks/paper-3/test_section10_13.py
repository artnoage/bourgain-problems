# Cheap numerical tests for Sections 10 and 13 (evidence only, no proof).
import numpy as np
rng=np.random.default_rng(138)

print("1. (13.1),(13.2): mixture law. S density x e^{-x}, U uniform, s = 2^{-i} S with 2^{-i-1} < U <= 2^{-i}, |gamma|^2 = S U")
n=4_000_000
S=rng.gamma(2.0,1.0,n); U=1.0-rng.random(n)       # U in (0,1]
i=np.floor(-np.log2(U)).astype(int); s=S*2.0**(-i); g=S*U; z=g/s
assert (z>0.5-1e-12).all() and (z<=1+1e-12).all()
print("   E|gamma|^2=%.4f (1), P(|gamma|^2>1)=%.4f (%.4f), mean and var of |zeta|^2: %.4f (0.75) %.5f (%.5f)"%(g.mean(),(g>1).mean(),np.exp(-1),z.mean(),z.var(),1/48))
print("   correlation of |zeta|^2 with s: %.5f, with log s: %.5f"%(np.corrcoef(z,s)[0,1],np.corrcoef(z,np.log(s))[0,1]))
print("   E s=%.4f (<=2), E s^{-1/2}=%.4f (<=2; disc: %.4f), sup_x P(s<x)/x on a grid: %.4f (<=1), sup_y P(s>y)e^{y/2-1}: %.4f (<=1)"%(
  s.mean(),(s**-0.5).mean(),(2.0**(i/2)).mean(),max((s<x).mean()/x for x in np.logspace(-4,0,30)),max((s>y).mean()*np.exp(y/2-1) for y in np.linspace(0.1,14,60))))

print("2. Lemma 13.1: sum_{<n><=Y} tau_n / log(eY), maximal over Y <= 2^17, in units of A^{1/2} (the lemma allows A^{-1/6})")
R=2**17; D=200
d=np.arange(-D,D+1); wd=np.maximum(1,abs(d)).astype(float)**-10.0
nn=np.arange(-R,R+1); jn=np.maximum(1,abs(nn)).astype(float)
res=[]
for t in range(200):
    n=2*(R+D)+1
    S=rng.gamma(2.0,1.0,n); U=1.0-rng.random(n); s=S*2.0**(-np.floor(-np.log2(U)))
    r=np.sqrt(s)
    c=np.convolve(r,wd,mode="valid")               # sum_d <d>^{-10} r_{n+d}, n=-R..R  (wd is even)
    core=r[D:-D]
    tau=(wd.sum()+(c+c[::-1])/core)/jn
    order=np.argsort(jn,kind="stable"); cs=np.cumsum(tau[order]); jj=jn[order]
    last=np.r_[jj[1:]!=jj[:-1],True]
    res.append((cs[last]/np.log(np.e*jj[last])).max())
res=np.array(res)
print("   200 sequences: median %.2f, 90%% %.2f, max %.2f;  A^{-1/6} = %.1f for A=1e-6, %.1f for A=1e-12, 2^{0.165*1e17} for the A of the paper"%(np.median(res),np.quantile(res,.9),res.max(),1e-6**(-1/6),1e-12**(-1/6)))

print("3. Lemma 10.1: |det(1+T)| >= prod(1-t_n), t_n = row sums (random complex matrices, also extremal sign patterns)")
worst=np.inf
for t in range(3000):
    k=rng.integers(1,30); tn=0.9*rng.random(k)/np.arange(1,k+1)
    M=rng.standard_normal((k,k))*(rng.random((k,k))<rng.random()+0.05)+0.0
    if t%2: M=M+1j*rng.standard_normal((k,k))*(M!=0)
    rs=np.abs(M).sum(1); rs[rs==0]=1; T=M/rs[:,None]*tn[:,None]
    if t%5==0: T=-np.diag(tn)
    worst=min(worst,abs(np.linalg.det(np.eye(k)+T))/np.prod(1-tn))
print("   minimal quotient |det|/prod(1-t_n) = %.6f (>=1; equality for T=-diag(t_n))"%worst)

print("4. (7.2): the measure of a strip, exact comparison with Monte Carlo for G(v)=xi.v on random boxes")
bad=0
for t in range(200):
    k=rng.integers(1,6); b=2.0**(-rng.integers(0,8,k)); xi=rng.integers(-3,4,k).astype(float)
    if not xi.any(): continue
    v=(2*rng.random((200000,k))-1)*b; G=v@xi; chi=rng.random()*np.abs(xi*b).sum()/2; c0=rng.random()*np.abs(xi*b).sum()
    p=(np.abs(G-c0)<=chi).mean(); ell=2*chi/(xi@xi)
    bound=ell*(np.abs(xi)/(2*b)).sum()
    if p>bound*1.02+0.005: bad+=1
print("   violations in 200 random cases:",bad)
