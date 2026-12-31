# numerical evidence only: int f^2 estimated by pair collisions at increasing resolution, lambda=0.25, special energies
import numpy as np, math
rng=np.random.default_rng(3); lam=float(__import__("sys").argv[1]); M=2_000_000; n=int(__import__("sys").argv[2])
for E in [2.0,2+lam,2+2*lam]:
    m=np.zeros(M,dtype=np.float64)
    for k in range(n): m=1/(lam*(2.0*rng.integers(0,2,M)-1)-E-m)
    th=np.mod(np.arctan(-m),math.pi)
    out=[]
    for j in (6,8,10,12,14,16,18):
        c=np.bincount(np.minimum((th/math.pi*2**j).astype(np.int64),2**j-1),minlength=2**j).astype(float)
        out.append((c*(c-1)).sum()/(M*(M-1.0))*2**j/math.pi)
    print('lam=%.3f E=%.3f  int f^2 at 2^6..2^18 bins:'%(lam,E),' '.join('%.4f'%x for x in out),flush=True)
