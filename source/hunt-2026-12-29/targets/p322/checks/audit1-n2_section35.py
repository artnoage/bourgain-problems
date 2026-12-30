"""UNCONDITIONAL-v1.md, Sections 1, 2, 3, 5: exact enumeration over all 2^n potentials (independent code)."""
import sys
import numpy as np
sys.path.insert(0, '..')
from chk_common import *

n = 18
W = words(n)
spec = {}


def ev(lam):
    if lam not in spec:
        spec[lam] = spectra(lam * W)
    return spec[lam]


print('--- (1.3): X_n((E,inf)) = ceil(theta_n(E)/pi - 1/2)')
bad = tot = 0
for lam in (0.25, 0.1):
    S = ev(lam)
    for E in (-2.2, -2.0, -0.7, 0.0, 0.3, 1.9, 2.0, 2.1, 2.24):
        t = theta(lam * W, E)[-1]
        c = np.ceil(t / PI - .5)
        near = np.min(np.abs(S - E), axis=1) < 1e-9
        bad += int(np.sum((c != np.sum(S > E, axis=1)) & ~near))
        tot += int(np.sum(~near))
print(f'    {tot} cases, {bad} violations')

print('--- Case 3: the two gaps, inclusion and (5.1)')
E0 = 2.25
for lam, I in [(0.25, (1.95, 2.25)), (0.25, (2.05, 2.25)), (0.25, (1.9, 2.1)), (0.25, (1.8, 1.95)), (0.25, (-0.1, 0.15)), (0.25, (0.5, 0.95)), (0.2, (1.9, 2.2)), (0.2, (-2.2, -1.8)), (0.1, (1.8, 2.1)), (0.1, (0.9, 1.3))]:
    a, b = I
    vs = lam * W
    ta, tb, pa, pb = theta(vs, a), theta(vs, b), phi(vs, a), phi(vs, b)
    D, Dp = ta - tb, pb - pa
    S = ev(lam)
    X = np.sum((S >= a - 1e-12) & (S <= b + 1e-12), axis=1)
    two = X >= 2
    l1 = int(np.sum((D[:, two] + Dp[:, two]) < PI - 1e-9))
    l1b = int(np.sum(D[-1] < (X - 1) * PI - 1e-9))
    hit = D >= .25
    tau = np.where(hit.any(axis=0), hit.argmax(axis=0), 10 ** 6)
    s = np.where(two)[0]
    r = np.arange(len(s))
    v1 = int(np.sum((tau[s] < 1) | (tau[s] > n)))
    v2 = int(np.sum(D[tau[s], s] >= 2.75)) + int(np.sum(Dp[tau[s], s] < .25))
    # law of Delta_j^+ = law of Delta_{n-j}; independence is structural
    law = max(np.max(np.abs(np.sort(Dp[j]) - np.sort(D[n - j]))) for j in range(n + 1))
    step = int(np.sum(D[1:] > 9 * D[:-1] + (b - a) + 1e-12))
    P2, Ptau = two.mean(), hit.any(axis=0).mean()
    mid = sum((tau == j).mean() * (D[n - j] >= .25).mean() for j in range(1, n + 1))
    print(f'    lam={lam} I={I}: P(X>=2)={P2:.5f} <= sum={mid:.5f} <= P(tau<=n)^2={Ptau**2:.5f}; violations: Lemma1 {l1},{l1b}; tau {v1}; gaps {v2}; (1.4) {step}; law of right gap {law:.1e}')

print('--- the same with small intervals (n=20), where the squares are small')
n2 = 20
W2 = words(n2)
for lam, a, d in [(0.25, 1.99, .01), (0.25, 1.75, .01), (0.25, 2.1, .02), (0.25, 0.0, .01), (0.2, 2.0, .02), (0.25, 1.5, .02)]:
    vs = lam * W2
    b = a + d
    ta, tb = np.zeros(len(vs)), np.zeros(len(vs))
    mx = np.zeros(len(vs))
    for j in range(n2):
        ta, tb = F(vs[:, j], a, ta), F(vs[:, j], b, tb)
        mx = np.maximum(mx, ta - tb)
    P2 = (np.ceil(ta / PI - .5) - np.ceil(tb / PI - .5) >= 2).mean()
    Pt = (mx >= .25).mean()
    print(f'    lam={lam} I=[{a},{b:.3f}]: P(X>=2)={P2:.2e} <= P(max gap >= 1/4)^2={Pt**2:.2e}')

print('--- Lemma 8: P(X([a,inf))>=2) <= P(>=1)^2 <= ((n+1)(1-N(a)))^2, and the decomposition at tau')
for lam in (0.25, 0.1):
    S = ev(lam)
    for a in (1.5, 1.9, 2.0, 2.05, 2.1, 2.15, 2.2):
        if a > 2 + lam:
            continue
        h = Hfun(lam, a, grid=1 << 15, iters=40000)
        X = np.sum(S >= a, axis=1)
        p1, p2, u = (X >= 1).mean(), (X >= 2).mean(), X.mean()
        # pathwise: tau = least j with an eigenvalue >= a of the box 1..j; then the box tau+1..n has one too
        sub = np.zeros((len(W), n + 1), dtype=int)
        t = theta(lam * W, a)      # X_{[1,j]}([a,inf)) = number of k with pi/2+k pi <= theta_j(a)
        cnt = np.floor(t / PI + .5).astype(int)
        cnt[0] = 0
        tau = np.where((cnt >= 1).any(axis=0), (cnt >= 1).argmax(axis=0), n + 1)
        s = np.where(X >= 2)[0]
        # eigenvalues >= a of the box tau+1..n: use the right phase started at n, box i+1..n has phi_i(a) with zero of w at n+1;
        ph = phi(lam * W, a)       # number of eigenvalues of {i+1..n} >= a:  -phi_i counted from pi/2: E eigenvalue iff phi_i in pi Z
        cr = np.floor(-ph / PI + 1).astype(int)    # phi_i(+inf)->pi/2-, decreasing E lowers phi_i; lattice points 0,-pi,.. >= phi_i(a)
        cr[n] = 0
        good = int(np.sum(cr[tau[s], s] < 1)) if len(s) else 0
        print(f'    lam={lam} a={a}: {p2:.5f} <= {p1**2:.5f} <= {((n+1)*(1-h.N))**2:.5f};  u_n/(n+1)={u/(n+1):.5f} <= 1-N={1-h.N:.5f};  decomposition violated {good} of {len(s)}; total monotone {bool(np.all(np.diff(cnt,axis=0)>=0))}')
