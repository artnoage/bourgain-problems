r"""Second step of Lemma 5(b) in high precision, D=1: |v_j - Phi_z(lambda~_j)| <= C N^{1/2} eta / gamma^2 with C = 76 (constant of the proof for D=1).
eta = max of (4.9) for i in S and of (E5), both computed in high precision.
Usage: python3 t9_poles_highprec.py R d B seed m digits KIND(random|sym|blocks|plateau|twolevel)"""
import os, sys, io, contextlib, re
here = os.path.dirname(os.path.abspath(__file__))
R_, d_, B_, seed_, m_, dig_, kind = sys.argv[1:8]
src = open(os.path.join(here, 't5_lemma5_full.py')).read()
if kind != 'random':
    s8 = open(os.path.join(here, 't8_structured.py')).read()
    ns = {}
    body = s8[s8.index('gen = {'):s8.index('}[kind]') + 1]
    exec(body, ns)
    line = "V = {x: rng.uniform(-B, B) for x in box}\n"
    src = src.replace(line, ns['gen'][kind])
sys.argv = ['x', '1', R_, d_, B_, seed_, m_, dig_]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(src, 't5', 'exec'))
out = buf.getvalue()

def cf(E, sites):
    """1/(E-V_1-1/(E-V_2-...)) for the chain of sites, first = neighbour of z"""
    r = mpfr(0)
    for s in reversed(sites):
        r = 1 / (E - mpfr(V[s]) - r)
    return r
zc = z[0]
right = [(zc + k,) for k in range(1, d + 1)]
left = [(zc - k,) for k in range(1, d + 1)]
Phi_hp = lambda E: E - cf(E, right) - cf(E, left)

# (E5) in high precision: eigenvectors of the two intervals of length d (mpmath)
mp.mp.dps = 260
def q_end(sites):
    n = len(sites)
    A = mp.zeros(n)
    for i, s in enumerate(sites):
        A[i, i] = mp.mpf(V[s])
        if i: A[i, i - 1] = A[i - 1, i] = mp.mpf(1)
    w, U = mp.eigsy(A)
    return sum(abs(U[0, k] * U[n - 1, k]) for k in range(n))
etaE5 = max(q_end(right), q_end(left))
eta49 = mp.mpf(gmpy2.digits(eta1)[0][:60] if False else str(eta1))
etaM = max(etaE5, eta49)
g = mp.mpf(float(gamma))
res = []
for i in S:
    lj = P1.refine(js[i])[0]
    k = int(np.argmin(np.abs(P2.w - float(lj))))
    lt = P2.refine(k)[0]
    diff = abs(vjs[i] - Phi_hp(lt))
    dl = abs(lj - lt)
    b1 = 4 * mp.sqrt(N) * etaM
    b2 = 76 * mp.sqrt(N) * etaM / g ** 2
    res.append((float(mp.mpf(str(dl)) / b1), float(mp.mpf(str(diff)) / b2), mp.nstr(mp.mpf(str(diff)), 3)))
hyp = 1000 * mp.sqrt(N) * etaM <= mp.mpf(s1) ** 2 * g ** 4
small = all(mp.mpf(r[2]) <= mp.mpf(sig) / 2 for r in res)
print(f"{kind} seed={seed_} |S|={len(S)}: gamma={float(gamma):.1e} sigma={float(sig):.1e} eta49={mp.nstr(eta49,3)} etaE5={mp.nstr(etaE5,3)} (4.7) with C1=1000: {bool(hyp)}; "
      f"|lam-lam~|/bound={[f'{r[0]:.1e}' for r in res]} |v-Phi|/bound={[f'{r[1]:.1e}' for r in res]} |v-Phi|={[r[2] for r in res]} <=sigma/2: {small}; t5: {'ALL OK' if 'ALL OK' in out else 'FLAG'}", flush=True)
