r"""D=2 (any D): Lemma 5(b) in high precision, for samples in which (4.7) with C_1=1000 holds.
Runs t5 (KIND random) or t8 (structured) and then computes tilde lambda_j and Phi_z(tilde lambda_j) in high precision,
and (E5) for the z of the lemma in high precision.  In t5/t8 sigma is replaced by the measured one, at most min(gamma^2, 1/2).
Usage: python3 t12_D2_poles.py D R d B seed m digits KIND"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
kind = sys.argv[8]
if kind == 'random':
    exec(compile(open(os.path.join(here, 't5_lemma5_full.py')).read(), 't5', 'exec'))
else:
    exec(compile(open(os.path.join(here, 't8_structured.py')).read(), 't8', 'exec'))


def phi_hp(E):
    n = len(P3.pts)
    A = [[(E - P3.V[r]) if r == c else (mpfr(-1) if c in P3.nbr[r] else mpfr(0)) for c in range(n)]
         + [mpfr(1) if P3.pts[r] in Yz else mpfr(0)] for r in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            if f != 0:
                for k in range(c, n + 1):
                    A[r][k] -= f * A[c][k]
    x = [mpfr(0)] * n
    for r in range(n - 1, -1, -1):
        x[r] = (A[r][n] - sum((A[r][k] * x[k] for k in range(r + 1, n)), mpfr(0))) / A[r][r]
    return E - sum((x[P3.idx[y_]] for y_ in Yz), mpfr(0)), sum((v * v for v in x), mpfr(0))


modes3 = [P3.refine(k) for k in range(len(P3.pts))]
shell = [P3.idx[w] for w in Bz if dist(w, z) == d]
ys = [P3.idx[w] for w in Yz]
eta5 = max(sum((abs(ph[u] * ph[w]) for _, ph, _ in modes3), mpfr(0)) for u in ys for w in shell)
eta = max(mpfr(eta1), eta5)
hyp = 1000 * gmpy2.sqrt(mpfr(N)) * eta <= mpfr(s1) ** 2 * mpfr(gamma) ** 4 and Rr >= 8 * d + 6
const = math.sqrt(2 * D) * 4 * D + 24 * D * math.sqrt(2 * D) + 36 * D * D
bound = const * gmpy2.sqrt(mpfr(N)) * eta / mpfr(gamma) ** 2
worst, wl, corr, lts = mpfr(0), mpfr(0), None, {}
for i in S:
    lj = P1.refine(js[i])[0]
    lt, _, _ = P2.refine(int(np.argmin(np.abs(P2.w - float(lj)))))
    lts[i] = lt
    ph, _ = phi_hp(lt)
    worst = max(worst, abs(vjs[i] - ph))
    wl = max(wl, abs(lj - lt))
    c_ = abs(ph - lt)
    corr = c_ if corr is None else min(corr, c_)
good = worst <= bound and wl <= 4 * D * gmpy2.sqrt(mpfr(N)) * eta
print(f"   t12 {kind}: eta(E5)={float(eta5):.2e}; (4.7) with C_1=1000, all of eta: {bool(hyp)}; max|v_j-Phi(lam~)|={float(worst):.2e} "
      f"(bound {const:.0f} N^.5 eta/gamma^2 = {float(bound):.2e}, sigma/2 = {sig/2:.2e}, min|Phi(lam~)-lam~| = {float(corr):.2e}); max|lam-lam~|={float(wl):.2e} "
      f"(bound {float(4*D*gmpy2.sqrt(mpfr(N))*eta):.2e}); {'OK' if good and all(ok.values()) else 'CHECK'}", flush=True)
