# Test of the conditions (L) and (C) of the fourth supplement for
#   psi_1(n)=|n|^alpha, psi_2(n)=log(1+n^2), psi_3(n)=sum_l sqrt(log(l+2)) (1-cos(2 pi n 2^-l)), psi_4(n)=sum_l (1-cos(2 pi n 2^-l))
# Numerical evidence only.
import numpy as np, math, random
rng=np.random.default_rng(1)
Lmax=40
lam=np.sqrt(np.log(np.arange(1,400)+2.0))

def psi_pow(a): return lambda n: np.abs(n.astype(float))**a
def psi_log(n): return np.log1p(n.astype(float)**2)
def psi_cantor(weights):
    def f(n):
        n=n.astype(np.int64); s=np.zeros(n.shape)
        for l in range(1,61):
            m=np.mod(n,1<<l) if l<=40 else n
            s+=weights[l-1]*(1-np.cos(2*np.pi*m/float(1<<l)))
        return s
    return f
psis={'|n|^0.25':psi_pow(.25),'|n|^0.5':psi_pow(.5),'|n|':psi_pow(1.),'|n|^2':psi_pow(2.),
      'log(1+n^2)':psi_log,'Thm S(d)':psi_cantor(lam),'Prop 2.6':psi_cantor(np.ones(400))}

# (C): best relative oscillation delta=(max-min)/(max+min) of psi on N0+N l, l=1..k, over 0<=N0<N<=Nmax
def best_osc(psi,k,Nmax):
    best=(9,None)
    tab=psi(np.arange(0,(k+1)*Nmax+1))
    for N in range(1,Nmax+1):
        N0=np.arange(0,N)[:,None]; l=np.arange(1,k+1)[None,:]
        v=tab[N0+N*l]
        mx=v.max(1); mn=v.min(1)
        d=(mx-mn)/(mx+mn)
        i=int(d.argmin())
        if d[i]<best[0]: best=(float(d[i]),(i,N))
    return best
print('best relative oscillation on progressions N0+Nl, l<=k, 0<=N0<N<=Nmax')
print('%-12s'%'psi',' '.join('k=%d,Nmax=%-5d'%(k,M) for k in (2,4,8) for M in (64,1024)))
for name,psi in psis.items():
    row=[]
    for k in (2,4,8):
        for M in (64,1024):
            row.append('%.4f        '%best_osc(psi,k,M)[0])
    print('%-12s'%name,' '.join(row))
print('lower bound for |n|^a: r=((k+1)/2)^a, delta>=(r-1)/(r+1):')
for a in (.25,.5,1,2):
    print(a,['%.4f'%((((k+1)/2)**a-1)/(((k+1)/2)**a+1)) for k in (2,4,8)])

# (L): inf over t<=s<=M of psi(s)/psi(t)
print('\ninf_{t<=s<=2^J} psi(s)/psi(t)   and inf over dyadic s>=2^m t')
for name,psi in psis.items():
    out=[]
    for J in (8,12,16):
        v=psi(np.arange(1,2**J+1)); cm=np.maximum.accumulate(v)
        r0=(v/cm).min()
        m=6
        # s>=2^m t : psi(s)/max_{t<=s/2^m}psi(t)
        s=np.arange(2**m,2**J+1); r=(v[s-1]/cm[s//2**m-1]).min()
        out.append('J=%d: %.4f, %.4f'%(J,r0,r))
    print('%-12s'%name,' | '.join(out))
