"""Independent numerical checks for a classical Schottky group in PSL_2(C) (two generators, generic centres, NOT Fuchsian).
 1. (2.1),(2.2),(2.3), Lemma 1(i),(ii): constants stay bounded when r -> 0
 2. Lemma 1(iii): the families S_r, partition of unity, transfer formula
 3. Lemma 2(i): |W_AB - W~_AB w_{a_k}| / (tau * maximal size);  Lemma 2(iii): |ratio-1|/tau
Everything in floating point: a sanity check, not a proof."""
import numpy as np, itertools, sys
rng = np.random.default_rng(5)

# ---- Schottky group: g_i maps the exterior of D(c_i,r_i) onto the interior of D(c_i',r_i') with a twist
ng = 4
ang = np.array([0, 4, 1, 6, 2, 7, 3, 5])*2*np.pi/8 + 0.06*rng.normal(size=8)
cen = 1.65*np.exp(1j*ang)*(1+0.03*rng.normal(size=8))
rad = 0.5*np.min(np.abs(cen[:, None]-cen[None, :]) + 99*np.eye(8), axis=1)*0.97
tw = np.exp(1j * np.array([0.7, 2.1, 4.0, 5.3]))
def gen(i):       # exterior of D(cen[2i]) -> interior of D(cen[2i+1]) : z -> c' + e^{it} r r'/(z-c)
    c, r, c2, r2 = cen[2*i], rad[2*i], cen[2*i+1], rad[2*i+1]
    M = np.array([[c2, tw[i]*r*r2 - c*c2], [1, -c]], complex)
    return M / np.sqrt(np.linalg.det(M))
G = [gen(i) for i in range(ng)]
gens = []
for g in G: gens += [g, np.linalg.inv(g)]
gens = np.array(gens)
inv = [i ^ 1 for i in range(2*ng)]
print("disjoint discs, min gap", min(abs(cen[i]-cen[j])-rad[i]-rad[j] for i in range(2*ng) for j in range(i)))

def pql(M):
    a, b, c, d = M[..., 0, 0], M[..., 0, 1], M[..., 1, 0], M[..., 1, 1]
    return a / c, -d / c, 1 / c**2
def act(M, z):
    return (M[..., 0, 0]*z + M[..., 0, 1]) / (M[..., 1, 0]*z + M[..., 1, 1])

# ---- all elements with |lambda| >= lmin (|lambda| decreases by a definite factor along reduced words)
def elements(lmin):
    out = []; M = gens.copy(); last = np.arange(2*ng)
    while len(M):
        keep = np.abs(1/M[:, 1, 0]**2) >= lmin
        M, last = M[keep], last[keep]
        out.append(M)
        NM, NL = [], []
        for j in range(2*ng):
            ok = last != inv[j]
            NM.append(M[ok] @ gens[j]); NL.append(np.full(ok.sum(), j))
        M, last = np.concatenate(NM), np.concatenate(NL)
    return np.concatenate(out)
LMIN = 2e-5
E = elements(LMIN)
p, q, l = pql(E)
print("number of elements with |lambda|>=%.0e:" % LMIN, len(E))

# ---- limit set points: images of a base point under long words
def limit_points(n, depth=26):
    pts = np.empty(n, complex)
    for t in range(n):
        w = [rng.integers(2*ng)]
        while len(w) < depth:
            j = rng.integers(2*ng)
            if j != inv[w[-1]]: w.append(j)
        z = 0.123 + 0.456j
        for j in reversed(w): z = act(gens[j], z)
        pts[t] = z
    return pts
L0 = limit_points(4000)
def dist_to_limit(x):
    """distance to the limit set: use Lambda ~ {p_g} for tiny lambda plus sample"""
    small = p[np.abs(l) < 2*LMIN]
    return np.array([np.min(np.abs(small - y)) for y in x])

# 1. (2.2)
i, j = rng.integers(len(E), size=(2, 2000))
PF, QF, LF = p[i], q[i], l[i]; PG, QG, LG = p[j], q[j], l[j]
ok = np.abs(PG - QF) > 1e-3
c = E[i] @ E[j]
PC, QC, LC = pql(c)
print("(2.2) max rel err:", np.max(np.abs(LF*LG/(PG-QF)**2/LC - 1)[ok]), np.max(np.abs(QG - LG/(QF-PG) - QC)[ok]))
# (2.3): hyperbolic distance of g o to (p_g,|l|), o=(z_o,1)
zo = L0.mean()
den = np.abs(zo - q)**2 + 1
hgt = np.abs(l) / den
pos = p - l*np.conj(zo - q)/den
dH = np.arccosh(1 + (np.abs(pos-p)**2 + (hgt-np.abs(l))**2) / (2*hgt*np.abs(l)))
for a, b in [(1e-1, 1), (1e-3, 1e-2), (2e-5, 1e-4)]:
    s = (np.abs(l) >= a) & (np.abs(l) < b)
    print("(2.3) |lambda| in [%.0e,%.0e): max dist %.3f" % (a, b, dH[s].max()))
# Lemma 1(i)
for a, b in [(1e-2, 1e-1), (3e-3, 1e-2), (1e-3, 3e-3)]:
    s = np.where((np.abs(l) >= a) & (np.abs(l) < b))[0]
    s = rng.choice(s, min(len(s), 400), replace=False)
    print("Lemma 1(i) lambda~%.0e: max dist(p,Lambda)/|lambda| = %.3f, dist(q,Lambda)/|lambda| = %.3f" %
          (a, np.max(dist_to_limit(p[s])/np.abs(l[s])), np.max(dist_to_limit(q[s])/np.abs(l[s]))))
# growth exponent
rs = 2.0**-np.arange(5, 15)
cnt = np.array([np.sum((np.abs(l) >= r) & (np.abs(l) < 2*r)) for r in rs]); print('counts', cnt); rs=rs[cnt>0]; cnt=cnt[cnt>0]
dl = np.polyfit(np.log(1/rs), np.log(cnt), 1)[0]
print("delta (orbit count) ~ %.4f ; counts*r^delta:" % dl, np.round(cnt*rs**dl, 3))
# Lemma 1(ii)
mx = 0
for _ in range(3000):
    x = p[rng.integers(len(p))] + 0.05*(rng.normal()+1j*rng.normal())
    r = 2.0**-rng.uniform(4, 14); rho = r*2.0**rng.uniform(0, 8)
    n = np.sum((np.abs(l) >= r/2) & (np.abs(l) <= 2*r) & (np.abs(p-x) <= rho))
    n2 = np.sum((np.abs(l) >= r/2) & (np.abs(l) <= 2*r) & (np.abs(q-x) <= rho))
    mx = max(mx, max(n, n2)/(rho/r)**dl)
print("Lemma 1(ii): max count/(rho/r)^delta = %.2f" % mx)

# ---- 3. Lemma 2: admissible words
def fam(r):
    return np.where((np.abs(l) >= r/1.5) & (np.abs(l) <= 1.5*r))[0]
def smooth(t):  # Lipschitz bump: 1 at 0, 0 for t>=1
    return np.clip(2*(1-t), 0, 1)
def wfun(g, z, r, d=dl, C=6.0):
    """model weight psi(g z)|g'(z)|^delta with psi a Lipschitz bump of radius C r at p_g"""
    gz = p[g] - l[g]/(z-q[g])
    return smooth(np.abs(gz-p[g])/(C*r)) * np.abs(l[g]/(z-q[g])**2)**d
def phat(g):
    return L0hat[g]
print("Lemma 2 (k=3):  tau   max|W-W~w|/(tau*sizes)   max|ratio-1|/tau   range |zeta|")
k = 3
for tau in [2.0**-5, 2.0**-7, 2.0**-9, 2.0**-11, 2.0**-13]:
    s = tau
    F = fam(tau)
    m1 = m2 = 0; zmin, zmax = 9e9, 0; cntok = 0
    small = p[np.abs(l) < 2*LMIN]
    for _ in range(4000):
        w = rng.choice(F, 2*k+1)         # a0 b1 a1 b2 a2 b3 a3
        ph = {}
        ok = True
        hat = []
        for g in w:
            jj = np.argmin(np.abs(small - p[g])); hat.append(small[jj])
        z, z2 = L0[rng.integers(len(L0), size=2)]
        # frozen weights
        fr = [wfun(w[t], hat[t+1], tau) for t in range(2*k)]
        x = z; act_w = [None]*(2*k+1); x2 = z2
        for t in reversed(range(2*k+1)):
            act_w[t] = wfun(w[t], x, tau)
            x = p[w[t]] - l[w[t]]/(x-q[w[t]]); x2 = p[w[t]] - l[w[t]]/(x2-q[w[t]])
        last = wfun(w[-1], z, tau); last2 = wfun(w[-1], z2, tau)
        Wt, Wf = np.prod(act_w), np.prod(fr)*last
        size = tau**(dl*(2*k+1))
        m1 = max(m1, abs(Wt-Wf)/(tau*size))
        if min(fr) > 0 and last > 0 and last2 > 0:
            cntok += 1
            u0 = 3.0 + 2.0j
            V = lambda v: (v-p[w[0]])/(u0-v)
            sig = l[w[0]]/(u0-p[w[0]])*tau**k*np.prod([l[w[2*t]] for t in range(1, k+1)])
            ze = [l[w[2*t-1]]/tau/(p[w[2*t-1]]-q[w[2*t-2]])**2/(q[w[2*t-1]]-p[w[2*t]])**2 for t in range(1, k+1)]
            zmin, zmax = min(zmin, *np.abs(ze)), max(zmax, *np.abs(ze))
            mm = lambda z: -1/(z-q[w[-1]])
            # differences V(Ez)-V(Ez') lose digits: evaluate through (2.1) with exact composition instead
            M = np.eye(2, dtype=complex)
            for g in w: M = M @ E[g]
            MV = np.array([[1, -p[w[0]]], [-1, u0]], complex); MV /= np.sqrt(np.linalg.det(MV)+0j)
            _, Q, Lam = pql(MV @ M)
            lhs = Lam*(z-z2)/((z-Q)*(z2-Q))
            m2 = max(m2, abs(lhs/(sig*np.prod(ze)*(mm(z)-mm(z2)))-1))
    print("   2^%-4d  %.3g   %.3g   [%.3g,%.3g]   admissible %d" % (np.log2(tau), m1, m2/tau, zmin, zmax, cntok))
