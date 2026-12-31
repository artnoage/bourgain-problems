"""Cheap checks of the statements that were so far verified by hand only.
(A) Lemma 2 on finite models: Lambda = 2^m points with weights, nested dyadic partitions P_0 (finest) ... P_n0 (coarsest), W finite with weights;
    q:=|S|<=1/4 plays the role of T^{-eps}: there must be y with nu{w: |A_i(w,y)|>=q^2 for all i} >= q^2/8.
(B) Lemma 4, jets: T(g_D-g_D')(y)-const = f(y)+O(T T^{-m(J+1)}), f=sum b_j((y-y*)/h)^j, b_j=((-1)^{j-1}/j) T h^j (P_j(D)-P_j(D')), P_j=sum sigma_l Re u_l^j,
    u=(y*-w)^{-1}; multiprecision; real and non-real w.
(C) (5.1) and (5.3) for random words of the group G1; Lemma 5(a)."""
import numpy as np, mpmath as mp
rng = np.random.default_rng(31)

# (A)
bad = 0; ratio = []
for rep in range(4000):
    m = int(rng.integers(3, 9)); M = 2**m; n = int(rng.integers(1, m+1)); NW = int(rng.integers(1, 12))
    mu = rng.random(M)**rng.integers(1, 4); mu /= mu.sum(); nu = rng.random(NW); nu *= rng.random()**0.2/nu.sum()
    lev = np.sort(rng.choice(np.arange(0, m+1), n, replace=False))             # block sizes 2^lev, increasing = coarser
    # xi: random signs with a small mean at random scales, so that intermediate conditional expectations may vanish
    xi = np.empty((NW, M), complex)
    for w in range(NW):
        s = np.ones(M, complex)
        for l in range(m):
            if rng.random() < 0.5: s *= np.repeat(np.exp(1j*rng.normal(size=M >> l)*rng.choice([0.3, 1, 3])), 1 << l)
        xi[w] = s*(rng.random(M) < 0.9)
    A = xi@mu; be = np.exp(-1j*np.angle(A)); S = abs((nu*be*A).sum())
    if S > 0.25: xi *= 0.25/S*0.999; S *= 0.25/S*0.999
    if S < 1e-6: continue
    ok = np.ones((NW, M), bool)
    for l in lev:
        b = 1 << l; ms = mu.reshape(-1, b).sum(1); c = (xi*mu).reshape(NW, -1, b).sum(2)/ms
        ok &= np.repeat(np.abs(c), b, axis=1) >= S*S*(1-1e-12)
    r = (nu@ok).max()/(S*S/8); ratio.append(r); bad += r < 1
print('(A) Lemma 2: models', len(ratio), 'violations', bad, ' smallest ratio measure/(q^2/8) = %.3g' % min(ratio))

# (B)
mp.mp.dps = 60
worst = 0; signs_ok = True
for rep in range(60):
    k = int(rng.integers(1, 4)); J = 8*k; T = mp.mpf(10)**int(rng.integers(6, 14)); ml = mp.mpf(1)/(4*k)
    h = T**(-ml)*mp.mpf(0.2); ys = mp.mpf(rng.uniform(-0.3, 0.3))
    def pt():
        w = mp.mpc(rng.choice([-1, 1])*rng.uniform(1.5, 3), rng.choice([0, rng.uniform(0, 2)])); return w
    D = [pt() for _ in range(2*k)]; Dp = [d+mp.mpf(10)**(-int(rng.integers(0, 6)))*mp.mpc(rng.uniform(-.3, .3), 0) for d in D]
    sg = [1]*k+[-1]*k
    g = lambda E, y: sum(s*mp.log(abs(y-w)) for s, w in zip(sg, E))
    P = lambda E, j: sum(s*((1/(ys-w))**j).real for s, w in zip(sg, E))
    b = [mp.mpf((-1)**(j-1))/j*T*h**j*(P(D, j)-P(Dp, j)) for j in range(1, J+1)]
    c = T*(g(D, ys)-g(Dp, ys))
    for x in (-1, -0.37, 0.5, 1):
        y = ys+x*h; err = abs(T*(g(D, y)-g(Dp, y))-c-sum(bj*mp.mpf(x)**(j+1) for j, bj in enumerate(b)))
        worst = max(worst, float(err/(4*k*T*h**(J+1))))
print('(B) Lemma 4: largest error/(4k T h^{J+1}) = %.3g  (T h^{J+1} <= T^{-1})' % worst)

# (C)
from schottky import G1 as G
def mob(g, z): return (g[0, 0]*z+g[0, 1])/(g[1, 0]*z+g[1, 1])
e1 = e3 = 0; lo, hi = 9e9, 0; inside = True
for rep in range(3000):
    n = int(rng.integers(2, 7)); wd = [int(rng.integers(4))]
    while len(wd) < n:
        x = int(rng.integers(4))
        if x != G.bar[wd[-1]]: wd.append(x)
    cut = int(rng.integers(1, n)); v, g = wd[:cut], wd[cut:]
    prod = lambda W: np.linalg.multi_dot([G.mat(a) for a in W]) if len(W) > 1 else G.mat(W[0])
    Mv, Mg, Ma = prod(v), prod(g), prod(wd)
    b = int(rng.choice([x for x in range(4) if x != G.bar[wd[-1]]])); y0 = G.c[b]+G.r[b]*rng.uniform(-1, 1)
    der = lambda M, y: 1/(M[1, 0]*y+M[1, 1])**2
    xv = -Mv[1, 1]/Mv[1, 0]; lam = 1/Mv[1, 0]**2; zg = mob(Mg, y0)
    e1 = max(e1, abs(der(Ma, y0)/(lam*der(Mg, y0)/(zg-xv)**2)-1))
    # Lemma 5(a): x_v in the interval of the reversed word, lambda_v comparable with |I_v|
    vb = [G.bar[a] for a in reversed(v)]; Mi = prod(vb[:-1]) if len(vb) > 1 else np.eye(2); a = vb[-1]
    en = sorted(mob(Mi, G.c[a]+s*G.r[a]) for s in (-1, 1)); inside &= en[0]-1e-12 <= xv <= en[1]+1e-12
    Mv1 = prod(v[:-1]) if len(v) > 1 else np.eye(2); a = v[-1]; L = abs(np.subtract(*[mob(Mv1, G.c[a]+s*G.r[a]) for s in (-1, 1)])); lo = min(lo, lam/L); hi = max(hi, lam/L)
    o = 0.1+2.0j; wv = mob(np.linalg.inv(Mv), o); p = mob(Mg, o); z1, eta = p.real, p.imag
    ch = 1+abs(o-mob(Ma, o))**2/(2*o.imag*mob(Ma, o).imag)
    e3 = max(e3, abs((abs(z1-wv)**2+eta**2)/(2*eta*wv.imag)/ch-1))
print('(C) (5.1): max rel. error %.2g ; (5.3) with cosh d(o,vgo)=cosh d(v^-1 o,go): %.2g ; x_v in I_(v reversed): %s ; lambda_v/|I_v| in [%.3g,%.3g]' % (e1, e3, inside, lo, hi))
