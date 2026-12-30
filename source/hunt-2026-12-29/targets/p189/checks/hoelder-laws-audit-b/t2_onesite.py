"""Test of the deterministic part of Section 3 ([G, Lemma 2], [G, Lemma 5], (3.2)) with ball arithmetic (python-flint, arb),
for unbounded and singular laws.  Box Lambda in Z^D, site z.  For the modes i of H_Lambda whose centre has first coordinate
<= z_1 - 2d - 2 (as in the proof of [G, Lemma 5]; d plays the role of the distance d there):
  (a) E_i - lambda_j solves e (v_j - V_z + tau_j(e)) = c_j                         [identity (4.3) of G]
  (b) |e_j - c_j/(v_j-V_z)| <= 9 D c_j^2/(gamma^2 |V_z-v_j|^3)                      [(3.2)], ratio printed
  (c) c_j >= (9/16) |V_z-v_j|^2 phi_i(z)^2 (Lemma 2(ii) with sigma_1:=|V_z-v_j|),    ratio printed (<= 1 required)
  (d) |v_j - Phi_z(lambda~_j)|                                                     (Lemma 5(b), exponentially small in d)
"""
import flint, random, itertools, sys, math
from flint import arb, acb, arb_mat, acb_mat
flint.ctx.prec = 1400
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 5)

def rnd():      # 60-digit random rational in (0,1)
    return arb(flint.fmpq(random.randrange(1, 10 ** 60), 10 ** 60))

def sample(law):
    u = rnd()
    if law == 'cauchy': return 6 * (arb.pi() * (u - arb(1) / 2)).tan()
    if law == 'gauss': return 12 * (-2 * rnd().log()).sqrt() * (2 * arb.pi() * u).cos()
    if law == 'cantor': return 40 * sum((arb(2 * random.randint(0, 1)) / arb(3) ** k for k in range(1, 100)), arb(0))
    if law == 'heavy': return random.choice([-1, 1]) * 5 / (1 - u) ** 4          # moments of order < 1/4 only

def ham(sites, V):
    idx = {s: i for i, s in enumerate(sites)}; n = len(sites)
    M = [[arb(0)] * n for _ in range(n)]
    for s, i in idx.items():
        M[i][i] = V[s]
        for k in range(len(s)):
            for e in (1, -1):
                t = list(s); t[k] += e; t = tuple(t)
                if t in idx: M[i][idx[t]] = arb(1)
    return arb_mat(M), idx

def eig(M, vec=True):
    A = acb_mat(M)
    if vec:
        E, Q = A.eig(right=True)
        n = M.nrows(); vs = []
        for l in range(n):
            # make real and normalised
            col = [Q[k, l] for k in range(n)]
            kk = max(range(n), key=lambda k: float(abs(col[k]).mid()) if float(abs(col[k]).mid()) == float(abs(col[k]).mid()) else 0)
            ph = col[kk]
            col = [(c / ph).real for c in col]
            nn = sum((c * c for c in col), arb(0)).sqrt()
            vs.append([c / nn for c in col])
        return [e.real for e in E], vs
    return [e.real for e in A.eig()], None

def dist(a, b): return max(abs(x - y) for x, y in zip(a, b))
def f(x): 
    m = x.abs_upper()
    return float(m) if m < arb(10) ** 300 else float('inf')
def lg(x):
    m = x.abs_upper()
    return -999.0 if m == 0 else float((m.log() / arb(10).log()).mid())

def run(D, R, d, law, w=None):
    sites = list(itertools.product(range(-R, R + 1), *[range(-(w or R), (w or R) + 1)] * (D - 1)))
    V = {s: sample(law) for s in sites}
    z = tuple([R - d - 1] + [0] * (D - 1))
    H, idx = ham(sites, V); E, Q = eig(H)
    s1 = [s for s in sites if s != z]; H1, i1 = ham(s1, V); L, P = eig(H1)
    nb = [s for s in s1 if sum(abs(a - b) for a, b in zip(s, z)) == 1]
    c = [sum((P[l][i1[y]] for y in nb), arb(0)) ** 2 for l in range(len(s1))]
    out = [s for s in sites if dist(s, z) > d]; Ho, io = ham(out, V); Lt, _ = eig(Ho, False)
    inn = [s for s in sites if 0 < dist(s, z) <= d]; Hb, ib = ham(inn, V)
    def Phi(e):
        n = len(inn)
        A = arb_mat([[(e if i == j else arb(0)) - Hb[i, j] for j in range(n)] for i in range(n)])
        x = A.solve(arb_mat([[arb(1) if s in nb else arb(0)] for s in inn]))
        return e - sum((x[ib[y], 0] for y in nb), arb(0))
    worst = dict(a=-999.0, b=0.0, c=0.0, d=-999.0); cnt = 0; cm = -999.0
    v = V[z]
    for i in range(len(sites)):
        xi = sites[max(range(len(sites)), key=lambda k: float(abs(Q[i][k]).mid()))]
        if xi[0] > z[0] - 2 * d - 2: continue
        j = min(range(len(s1)), key=lambda l: float(abs(L[l] - E[i]).log().mid()) if not (L[l]-E[i]).contains(0) else -1e9)
        oth = [l for l in range(len(s1)) if l != j]
        gam = min(float(abs(L[j] - L[l]).mid()) for l in oth); gam = arb(min(gam, 1.0))
        vj = L[j] - sum((c[l] / (L[j] - L[l]) for l in oth), arb(0))
        e = E[i] - L[j]
        tau = e + sum((c[l] * e / ((L[j] - L[l]) * (L[j] - L[l] + e)) for l in oth), arb(0))
        worst['a'] = max(worst['a'], lg((e * (vj - v + tau) - c[j]) / c[j]))
        sg = abs(v - vj)
        if (c[j] - sg ** 2 * gam ** 2 / (40 * D)).upper() <= 0:
            bd = 9 * D * c[j] ** 2 / (gam ** 2 * sg ** 3)
            worst['b'] = max(worst['b'], f((e - c[j] / (vj - v)) / bd))
            worst['c'] = max(worst['c'], f(arb(9) / 16 * sg ** 2 * Q[i][idx[z]] ** 2 / c[j]))
        jt = min(range(len(out)), key=lambda l: float(abs(Lt[l] - L[j]).log().mid()) if not (Lt[l]-L[j]).contains(0) else -1e9)
        worst['d'] = max(worst['d'], lg(vj - Phi(Lt[jt]))); cm = max(cm, lg(c[j])); cnt += 1
    print(f"D={D} |Lambda|={len(sites)} d={d} {law:7s} modes={cnt:3d}  log10 rel. error of (4.3): {worst['a']:8.1f}   (3.2) ratio {worst['b']:.4f}"
          f"   (ii) ratio {worst['c']:.4f}   log10 max|v_j-Phi_z| {worst['d']:7.1f}   log10 max c_j {cm:7.1f}", flush=True)

for law in ('cauchy', 'gauss', 'cantor', 'heavy'):
    for d in (2, 4, 6, 8): run(1, 20, d, law)
for law in ('cauchy', 'gauss', 'cantor', 'heavy'):
    for d in (1, 2): run(2, 8, d, law, w=3)
