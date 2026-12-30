"""Lemma 2.3: smallest value of avg(theta|v|^2)/avg|v|^2 over the admissible v on Z/N_1, for growing N_1.
theta depends on the P-fibre in a non-trivial way (the zero set moves with t), and controls are included:
(a) |R| >= 2 nu  : lower bound must stay away from 0;
(b) |R| = 2 nu - 1 or smaller, zero sets designed to break the rotation argument: should tend to 0 for some theta."""
import numpy as np
rng = np.random.default_rng(1)

def min_eig(P, R, L, N1, theta):
    s = np.arange(N1); ds = np.minimum(s, N1 - s)
    ok = np.array([(k % P) not in R for k in s]) | (ds <= L)
    S = s[ok]
    # Gram matrix of theta on the admissible frequencies: hat theta(s-s')
    th = np.fft.fft(theta) / N1
    A = th[(S[:, None] - S[None, :]) % N1]
    return np.linalg.eigvalsh((A + A.conj().T) / 2)[0]

def bump(x, r):               # 0 for |x|<=r, positive outside, continuous
    d = np.abs((x + .5) % 1 - .5)
    return np.minimum(1, np.maximum(0, d - r) * 20)

def theta_from_centres(cent, r, t):
    out = np.ones_like(t)
    for c in cent: out = out * bump(t - c, r)
    return out

for P, R, L in ((9, [2, 3, 4, 5], 0), (9, [2, 3, 4, 5], 1), (9, [2, 3, 4, 5], 3), (27, list(range(7, 19)), 1), (27, list(range(7, 19)), 4)):
    nu = len(R) // 2
    for name in ("disjoint arcs", "one long arc"):
        if name == "disjoint arcs":
            # nu short arcs such that each P-fibre meets the zero set in at most nu points
            cent = [(3 * k + .13 * k) / P for k in range(nu)] if 3 * nu <= P else [(2 * k + .13 * k) / P for k in range(nu)]
            r = .45 / P
        else:
            cent = [0.]; r = (nu - .1) / (2 * P)
        vals = []; cnt = 0
        for j in range(1, 7):
            N1 = P * 3 ** j
            if N1 > 2500: break
            best = 9
            for off in np.linspace(0, 1 / N1, 4, endpoint=False):
                t = np.arange(N1) / N1 + off
                th = theta_from_centres(cent, r, t)
                cnt = max(cnt, max((th.reshape(P, -1) == 0).sum(0)))
                best = min(best, min_eig(P, set(R), L, N1, th))
            vals.append(best)
        print("P=%d |R|=%d nu=%d L=%d %-14s min over offsets for N1=P*3^j:" % (P, len(R), cnt, L, name), ["%.2e" % v for v in vals])

# control: |R| = nu (enough without exceptional frequencies, not enough with them).
# P=9, R={2,3}, nu=2.  With exceptional frequencies |s|<=L the inequality |R|>=2nu is violated.
P, R = 9, [2, 3]
for L in (0, 1, 2, 3):
    vals = []
    for j in range(1, 6):
        N1 = P * 3 ** j; best = 9
        for off in np.linspace(0, 1 / N1, 4, endpoint=False):
            t = np.arange(N1) / N1 + off
            th = theta_from_centres([0.], 1.9 / (2 * P), t)
            best = min(best, min_eig(P, set(R), L, N1, th))
        vals.append(best)
    print("control |R|=nu=2, one arc of length 1.9/P, L=%d:" % L, ["%.2e" % v for v in vals])
# control 2: zero set = union of residues J for all tau, i.e. theta periodic mod 1/P in tau is impossible for few zeros; use
# theta = 0 on a set with nu=5 > |R|/2 = 2
P, R = 9, [2, 3, 4, 5]
for r in (3.9, 4.9, 5.9):
    vals = []
    for j in range(1, 6):
        N1 = P * 3 ** j; best = 9
        for off in np.linspace(0, 1 / N1, 4, endpoint=False):
            t = np.arange(N1) / N1 + off
            best = min(best, min_eig(P, set(R), 3, N1, theta_from_centres([0.], r / (2 * P), t)))
        vals.append(best)
    print("control |R|=4, one arc of length %.1f/P, L=3:" % r, ["%.2e" % v for v in vals])
