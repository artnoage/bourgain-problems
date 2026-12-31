"""Test of second derivation (B): phi = kappa_0 Im prod_h (1 + i d^(-1/2) eps_h Re h), kappa_0 = 1/(2 sqrt e).
1. H = d independent elements of order q (q=2..6): |phi|<=1/2; mean over eps of int S phi = kappa_0 * int h Re h (exact, all signs);
2. two sets in F_2^n with overlap r: max over u of |int u phi_1 phi_2| (Walsh transform);
3. full measure N^t for three letters gamma_i over Z_q-type groups: N^t>0, int N^t=1, coefficients <= max of |int u prod phi_i|,
   also with 2 gamma_i in Gamma_1 (letters of order 2 modulo Gamma_1 and letters of infinite order modelled by order 7)."""
import numpy as np, itertools, math
rng=np.random.default_rng(5)
k0=1/(2*math.sqrt(math.e))
print('1.')
for q in (2,3,4,5,6):
    for d in (2,3,4,5,6):
        if q**d>20000: continue
        pts=np.array(list(itertools.product(range(q),repeat=d)))
        h=np.exp(2j*np.pi*pts/q)              # columns: the elements h of H
        mean=0; sup=0
        for e in itertools.product((1,-1),repeat=d):
            e=np.array(e)
            phi=k0*np.prod(1+1j*e*h.real/math.sqrt(d),axis=1).imag
            S=(h*e).sum(axis=1)/math.sqrt(d)
            mean+=(S*phi).mean()/2**d; sup=max(sup,abs(phi).max())
        exact=k0*(1 if q==2 else .5)
        assert abs(mean-exact)<1e-12 and sup<=.5+1e-12
        print('  q=%d d=%d: mean int S phi = %.6f (= %.6f), sup|phi| = %.4f'%(q,d,mean.real,exact,sup))
def wht(a):
    a=a.copy(); n=len(a); s=1
    while s<n:
        a=a.reshape(-1,2,s); a=np.stack([a[:,0]+a[:,1],a[:,0]-a[:,1]],axis=1).reshape(-1); s*=2
    return a/n
print('2. two sets of d independent elements of F_2^n, overlap r (after no translation), random signs')
def par(n):
    x=np.arange(2**n,dtype=np.int64); return x
def chi(x,v):
    y=x&v; p=np.zeros_like(y)
    while True:
        p^=y&1; y>>=1
        if not y.any(): break
    return 1-2*p
def phi(x,H):
    d=len(H); r=np.ones(len(x),complex)
    for v in H: r*=1+1j*rng.choice((1,-1))*chi(x,v)/math.sqrt(d)
    return k0*r.imag
for d in (4,8,9):
    for r in (0,1,d//2,d):
        n=2*d-r; x=par(n)
        H1=[1<<i for i in range(d)]; H2=H1[:r]+[1<<(d+i) for i in range(d-r)]
        a=wht(phi(x,H1)*phi(x,H2)); print('  d=%d overlap %d: max_u |int u phi_1 phi_2| = %.4f'%(d,r,abs(a).max()))
print('3. N^t for three letters')
def test(q,d,ql,sets):
    # group: Z_q^nb (Gamma_1) x prod Z_ql (letters)
    nb=max(max(S) for S in sets)+1; dims=[q]*nb+list(ql); L=len(ql)
    grid=np.indices(dims).astype(float); hh=[np.exp(2j*np.pi*grid[i]/q) for i in range(nb)]
    let=[np.exp(2j*np.pi*grid[nb+i]/ql[i]) for i in range(L)]
    ph=[]
    for S in sets:
        r=1
        for i in S: r=r*(1+1j*rng.choice((1,-1))*hh[i].real/math.sqrt(d))
        ph.append(k0*r.imag)
    t=np.exp(2j*np.pi*rng.random(L)); N=1
    for i in range(L): N=N*(1+(t[i]*let[i]).real*ph[i])
    F=np.fft.fftn(N)/N.size
    M=0
    for r in range(1,L+1):
        for I in itertools.combinations(range(L),r):
            p=1
            for i in I: p=p*ph[i]
            M=max(M,abs(np.fft.fftn(p)/N.size).max())
    c0=F.flat[0].real; G=abs(F); G.flat[0]=0
    assert N.min()>0 and abs(c0-1)<1e-12 and G.max()<=M+1e-12
    print('  q=%d d=%d letters of order %s modulo Gamma_1: min N = %.3f, int N = %.6f, largest coefficient %.4f <= %.4f'%(q,d,ql,N.min(),c0,G.max(),M))
test(2,4,(2,2,2),[(0,1,2,3),(3,4,5,6),(6,7,8,0)])
test(3,3,(2,3,7),[(0,1,2),(2,3,4),(4,5,0)])
test(4,3,(2,2,4),[(0,1,2),(2,3,4),(4,5,0)])
test(5,2,(2,7,7),[(0,1),(1,2),(2,3)])
