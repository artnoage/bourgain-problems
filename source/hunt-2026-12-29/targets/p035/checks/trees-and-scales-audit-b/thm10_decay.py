# sup_t sum_c |phi_s(t,c)| = E|sum_k eps_k zeta_k(t)| for larger N (random t; evidence only): decay like N^(-1/2).
import numpy as np
rng=np.random.default_rng(3)
def zeta(frac,S,L,g,s):
    # position in the period (length S*L*r_k), value of zeta_k = (g/r_k) * int (1 - S 1_{W^s})
    x=frac*S*L                      # in units of r_k
    inside=np.clip(x-s*L,0,L)
    return g*(x-S*inside)
def run(S,L,R,N,T=300):
    g=2./N; best=0.
    signs=1.-2.*((np.arange(2**N)[:,None]>>np.arange(N))&1)
    worst_z=0.
    for _ in range(T):
        dig=rng.integers(0,R,size=N+30)          # digits of t in base R
        fr=np.array([sum(dig[k+j]*R**-(j+1.) for j in range(30)) for k in range(1,N+1)])  # frac(R^k t), k=1..N
        for s in range(S):
            z=zeta(fr,S,L,g,s); worst_z=max(worst_z,np.abs(z).max())
            best=max(best,np.abs(signs@z).mean())
    return best,worst_z<=S*L*g+1e-12
for S,L,R in ((2,1,4),(3,2,5)):
    print('S,L,R =',S,L,R)
    for N in (1,2,4,8,12,16):
        b,ok=run(S,L,R,N,T=60 if N>12 else 300)
        print('  N=%2d  max over sampled t of sum_c|phi_s| = %.4f   times sqrt N = %.3f   bound 2SL/sqrt N = %.4f   |zeta|<=SLg: %s'%(N,b,b*N**.5,2*S*L/N**.5,ok))
