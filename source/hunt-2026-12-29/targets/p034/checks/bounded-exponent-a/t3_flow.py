# Gaussian averages in 2.2 and 2.5 of [M] (Monte Carlo).
# By scaling u(t) = E V(sqrt(t) M_1), so u'(t) = (1/2t) E int H_M dnu^M (M = M(t)); V is C^{1,1}, hence also
# u'(t) = (kappa^2/2K) E Laplace V(M(t)).  Checked:
#   (i)   u'(t) >= (kappa^2 d/2)(1 - E omega(M(t)))            (Lemma 2.2 with Phi = omega)
#   (ii)  exact trace of the second derivative (Lagrangian formula) reproduces u'(t)
#   (iii) E last term <= F(2k^2+k^2 t) + 2 y d,  (iv) E log sum |nu_M^|^4 <= 2F(3k^2 t) + 4 y d
#   (v)   y' <= (kappa^2/2) E Phi(M(t)),  E D_M <= y d
import sys
import numpy as np
from solver import Group, solve, cond_exp

rng = np.random.default_rng(3)


def exact_trace(G, A, s, delta):
    """sum over real directions e_a, i e_a of D^2V = max_f 2<H,f> - |f|^2 - sum mu_chi s_chi(f)^2/delta, r_chi(f)=0"""
    w, C = s['w'], G.C
    cons, pen = [np.ones(G.n)], []
    for chi in s['actreps']:
        c = np.conj(C[chi]) @ w
        ph = np.conj(c) / abs(c)
        r = np.real(ph * np.conj(C[chi]))
        cons.append(r)
        if not G.real[chi]:
            pen.append((abs(s['lam'][chi]) / delta, np.imag(ph * np.conj(C[chi]))))
    sq = np.sqrt(w)
    Q, _ = np.linalg.qr((np.array(cons) * sq).T)
    P = np.eye(G.n) - Q @ Q.T
    B = np.eye(G.n)
    for m, v in pen:
        vv = P @ (sq * v)
        B += m * np.outer(vv, vv)
    tr = 0.0
    for a in A:
        for h in (C[a].real, -C[a].imag):
            hh = P @ (sq * h)
            tr += hh @ np.linalg.solve(B, hh)
    return tr


def run(ords, kA, delta, kappa, ts, ns):
    G = Group(*ords)
    C = G.C
    nonzero = [i for i in range(G.n) if i != G.zero]
    A = rng.choice(nonzero, size=kA, replace=False)
    d = np.log(G.n)
    K = kA / d
    X = np.real(C[A].sum(axis=0)) / K
    XX = X[G.sub]
    F = lambda s: float(np.log(np.mean(np.exp(s * X))))
    N = G.exponent
    print(f'G={ords} |A|={kA} delta={delta} kappa={kappa} K={K:.2f} d={d:.3f}')
    for t in ts:
        st = np.zeros((ns, 9))
        for i in range(ns):
            M = kappa * np.sqrt(t / K) * (rng.normal(size=kA) + 1j * rng.normal(size=kA))
            H = np.real(M @ C[A])
            s = solve(G, H, delta)
            w = s['w']
            logZ = H.max() + np.log(np.mean(np.exp(H - H.max())))
            mu = np.exp(H - logZ) / G.n
            U = G.generated(s['active'])
            if s['active']:
                om = sum(float(w @ np.abs(cond_exp(G, w, U, C[a])[0]) ** 2) for a in A) / kA
            else:
                om = float(np.mean(np.abs(C[A] @ w) ** 2))
            last = np.log(np.sum(np.outer(mu, mu) * np.exp(2 * kappa ** 2 * XX)))
            S4 = np.log(np.sum(np.abs(np.conj(C) @ mu) ** 4))
            DM = logZ - s['V']
            Phi = (2 * DM + 4 * delta ** -4 * np.log(N) * (2 * DM + 0.5 * S4) + last) / (2 * kappa ** 2 * d)
            h2 = np.mean(H ** 2)                # control variate, E h2 = kappa^2 t d exactly
            tr_i = exact_trace(G, A, s, delta)
            assert tr_i >= kA * (1 - om) * (1 - 1e-9) - 1e-9, (tr_i, kA * (1 - om))      # Lemma 2.1, sample by sample
            st[i] = [s['V'] - h2 / 2, w @ H - h2, om, tr_i, last, S4, DM, Phi, len(s['active']) > 0]
        m = st.mean(axis=0)
        se = st.std(axis=0) / np.sqrt(ns)
        y = -m[0] / d
        up = (m[1] + kappa ** 2 * t * d) / (2 * t)
        low = kappa ** 2 * d / 2 * (1 - m[2])
        tr = kappa ** 2 / (2 * K) * m[3]
        diff = (st[:, 1] + kappa ** 2 * t * d) / (2 * t) - kappa ** 2 / (2 * K) * st[:, 3]
        z = diff.mean() / (diff.std() / np.sqrt(ns))
        yp = kappa ** 2 / 2 - up / d
        exc = max((low - up) / (se[1] / (2 * t) + kappa ** 2 * d / 2 * se[2]), (m[6] - y * d) / (se[6] + se[0]),
                  (m[4] - F(2 * kappa ** 2 + kappa ** 2 * t) - 2 * y * d) / (se[4] + 2 * se[0]), (m[5] - 2 * F(3 * kappa ** 2 * t) - 4 * y * d) / (se[5] + 4 * se[0]))
        ok = up >= low - 4 * (se[1] / (2 * t) + kappa ** 2 * d / 2 * se[2]) and \
            m[4] <= F(2 * kappa ** 2 + kappa ** 2 * t) + 2 * y * d + 4 * (se[4] + 2 * se[0]) and \
            m[5] <= 2 * F(3 * kappa ** 2 * t) + 4 * y * d + 4 * (se[5] + 4 * se[0]) and \
            yp <= kappa ** 2 / 2 * m[7] + 4 * (se[1] / (2 * t * d) + kappa ** 2 / 2 * se[7]) and m[6] <= y * d + 4 * (se[6] + se[0])
        print(f"  t={t:4.2f} active {m[8]:.2f} | u'={up:.4f}(+-{se[1]/(2*t):.4f}) trace {tr:.4f} (z={z:+.1f}) >= {low:.4f} | "
              f"last {m[4]:.4f} <= {F(2*kappa**2+kappa**2*t)+2*y*d:.4f} | S4 {m[5]:.4f} <= {2*F(3*kappa**2*t)+4*y*d:.4f} | "
              f"y'={yp:.4f} <= {kappa**2/2*m[7]:.3g} | D {m[6]:.4f} <= {y*d:.4f}(+-{se[0]:.4f}) {'ok' if ok else 'FAIL'} (largest excess {exc:+.1f} s.e.)")


if __name__ == '__main__':
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    run((2, 2, 2, 2), 9, 0.3, 1.0, (0.1, 0.4, 1.0), ns)
    run((2, 2, 2, 2), 15, 0.4, 1.0, (0.2, 1.0), ns)
    run((3, 3, 3), 13, 0.3, 1.0, (0.2, 1.0), ns)
    run((4, 4), 10, 0.25, 1.0, (0.2, 1.0), ns)
    run((6, 2), 11, 0.3, 0.8, (0.3, 1.0), ns)
    run((2, 2, 2, 2, 2), 25, 0.35, 1.2, (0.3, 1.0), ns)
    run((4, 2, 2), 3, 0.2, 1.0, (0.3, 1.0), ns)
