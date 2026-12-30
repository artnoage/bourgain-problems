"""Numerical illustration of Step 2 of Prop. 7.3 (evidence, not proof).
Low index k=e_1.  All pairs (b,j)=(j+1,j), j>=2, give k'=e_1+e_j-e_{j+1} with k'.lambda = lambda_1+lambda_j-lambda_{j+1} -> lambda_1-1:
infinitely many divisors that are small at the same time.  We compare the measure of the union over all j<=NM of {|k'.lambda|<=u}
with the bound of the paper: J_* single events (j<=J_*) + ONE event for all j>J_*, each estimated by slicing in the direction v_1 only.
lambda_j^2 = j^2+v_j+sum_l W_jl^2/(j^2-l^2)+O(|v|^3) (|v|<=2e-4: the neglected term is < 1e-10/j)."""
import numpy as np
rng = np.random.default_rng(5)
rs = 1/2560
NM = 4000          # number of modes
I = 60             # v_i is drawn for i<=I exactly, for i>I only its diagonal contribution v_j is kept (kappa_i=kappa_1 i^-2)
S = 4000           # samples
i = np.arange(1, 2*NM+2)
kap = i**-2.0; kap *= rs/kap.sum()
j = np.arange(1, NM+1)
lam = np.empty((S, NM))
for a in range(S):
    v = kap*rng.uniform(-1, 1, i.size)
    vv = np.concatenate([[0.0], v])          # vv[0]=0
    L = j**2.0 + v[:NM]
    sec = np.zeros(NM)
    # second order: W_jl = v_{(j+l)/2}-v_{|j-l|/2}, l=j+2m or j-2m, |m|<=I
    for m in range(1, I+1):
        l = j+2*m; W = vv[np.minimum((j+l)//2, 2*NM)]-vv[m]; sec += W**2/(j**2.0-l**2.0)
        l = j-2*m; ok = l >= 1
        W = vv[(j[ok]+l[ok])//2]-vv[m]; sec[ok] += W**2/(j[ok]**2.0-l[ok]**2.0)
    lam[a] = np.sqrt(L+sec)
print("max j|lambda_j-j| = %.3e  (bound 1/160 = 6.25e-3)" % np.max(j*np.abs(lam-j)))
res = np.abs(lam[:, [0]]+lam[:, 1:-1]-lam[:, 2:])     # j=2..NM-1
print("kappa_1 = %.3e; divisors for j -> infinity have the size |lambda_1-1| <= %.2e" % (kap[0], np.abs(lam[:, 0]-1).max()))
beta = 5/16/(1+1/160)                                  # lower bound for the derivative along d=sgn k = e_1  (proof of Lemma 7.2(b))
one = lambda u: min(1.0, u/(kap[0]*beta))              # Lemma 6.2 with one direction
eps = np.max(np.abs((lam[:, 1:-1]-j[1:-1])-(lam[:, 2:]-j[2:])), axis=0)*j[1:-1]
print("sup_j j|omega_j-omega_{j+1}+1| = %.3e (paper: 1/50)" % eps.max())
c0 = eps.max()                                         # sharp constant instead of 1/50, otherwise the bound is trivial for these small potentials
print("%9s %12s %12s %14s %10s" % ("u", "P(union)", "P(j=2 only)", "sum over all j", "bound"))
for u in (1e-9, 1e-8, 1e-7, 1e-6, 3e-6, 1e-5, 3e-5):
    hit = res <= u
    bound = min(J*one(u)+one(u+c0/J) for J in np.unique(np.logspace(0, 3.5, 60).astype(int)))
    print("%9.0e %12.5f %12.5f %14.3f %10.4f" % (u, hit.any(1).mean(), hit[:, 0].mean(), hit.mean(0).sum(), min(1, bound)))
