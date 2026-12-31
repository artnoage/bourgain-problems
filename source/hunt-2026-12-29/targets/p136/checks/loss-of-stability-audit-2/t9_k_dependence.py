# Own test 9: size of max|l_i|/(eps P tau^2) as function of k, compared with the leading term of the second derivation:
# after pulse i,  l_i(t) ~ -gamma [ w0 + 2 a1 rho^2 + sum_p W_p b_p^2 w_p + sum_p 2 a_p n_p^{-2s} rho_p^2 * b_p^2 W_p ] (t-t_i)
# (force of pulse i, and shift of the frequencies caused by it).
from math import prod
m, s, sp, R, lam1 = 81, 0.25, 0.1, 1.0, 0.3
r = R/4; om = m**(2*s+2)
obs = {1: 0.02808, 2: 0.02814, 3: 0.02823, 5: 0.02846, 8: 0.02887, 12: 0.02952}
ratio = 0.0566/4         # gamma/(epsP tau/2)/4 from the logs
rho = 0.75*R - 0.5*R/600 # last segment
base = None
for k in (1, 2, 3, 5, 8, 12):
    be = r/k**0.5
    w0 = lam1+rho**2
    w = [p*om+(3*m+p-1)**(2*sp-2*s)*be**2 for p in range(1, k+1)]
    chi = [-prod((w[q]**2-w0**2)/(w[q]**2-w[p]**2) for q in range(k) if q != p) for p in range(k)]
    b = [chi[p]*rho*w0/(be*w[p]) for p in range(k)]
    W = [(3*m+p)**(2*s) for p in range(k)]
    S = sum(W[p]*b[p]**2*w[p] for p in range(k))
    S2 = sum(2*(3*m+p)**(2*sp-2*s)*be**2*W[p]*b[p]**2 for p in range(k))
    pred = ratio*(w0+2*rho**2+S+S2)
    if base is None: base = pred
    print(f"k={k:2d}  sum chi={sum(chi):+.6f}  absorber term {S:.5f} (+{S2:.1e})  predicted {pred:.5f}  ratio to k=1: predicted {pred/base:.4f}  observed {obs[k]/obs[1]:.4f}")
print("asymptotic size of the absorber term: <= k b_*^2 (4m)^{2s} 2k om = 2*24^2 Om^2 4^{2s} k^3/m^2 -> 0")
