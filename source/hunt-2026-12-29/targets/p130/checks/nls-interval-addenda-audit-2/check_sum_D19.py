"""The r=4 part of the sum in (D.19), with A=1, |X_n| = |n|^(1/20) W(|n|)^(-1/2), cut off at |n|<=R.
 S(R)     = sum |Psi|/|D| prod|X|          (with the cancellation)
 S_abs(R) = sum (sum_i W(w_i))/|D| prod|X| (without the cancellation)
Dyadic increments are printed: S must converge like R^-0.9, S_abs must grow like R^0.1.
"""
import numpy as np


def run(R, lW):
    n = np.arange(-R, R + 1)
    absn = np.abs(n).astype(float)
    absn[R] = 1.0
    lw = lW(absn)
    lx = 0.05 * np.log(absn) - 0.5 * lw
    ok = n != 0
    S = np.zeros(20)
    Sabs = np.zeros(20)
    # letters a,b (sign +), c,d (sign -), a+b=c+d
    for ia in range(2 * R + 1):
        a = n[ia]
        if a == 0:
            continue
        b = n[:, None]
        c = n[None, :]
        d = a + b - c
        inside = (np.abs(d) <= R)
        idx = np.clip(d + R, 0, 2 * R)
        D = a * a + b * b - c * c - d * d
        good = inside & ok[:, None] & ok[None, :] & (d != 0) & (D != 0)
        bi, ci = np.nonzero(good)
        if len(bi) == 0:
            continue
        di = idx[bi, ci]
        Dv = np.abs(D[bi, ci]).astype(float)
        L = lx[ia] + lx[bi] + lx[ci] + lx[di]
        mx = np.maximum(np.maximum(lw[ia], lw[bi]), np.maximum(lw[ci], lw[di]))
        Psi = np.abs(np.exp(lw[ia] - mx) + np.exp(lw[bi] - mx) - np.exp(lw[ci] - mx) - np.exp(lw[di] - mx))
        Pabs = np.exp(lw[ia] - mx) + np.exp(lw[bi] - mx) + np.exp(lw[ci] - mx) + np.exp(lw[di] - mx)
        top = np.maximum(np.maximum(abs(a), absn[bi]), np.maximum(absn[ci], absn[di]))
        bucket = np.floor(np.log2(top) + 1e-9).astype(int)
        e = np.exp(L + mx) / Dv
        S += np.bincount(bucket, weights=Psi * e, minlength=20)
        Sabs += np.bincount(bucket, weights=Pabs * e, minlength=20)
    return S, Sabs


if __name__ == "__main__":
    R = 511
    for name, lW in (("W=w^12", lambda w: 12 * np.log(w)),
                     ("L'=8(1+t)^0.5", lambda w: 8 * ((1 + np.log(w)) ** 1.5 - 1) / 1.5)):
        S, Sabs = run(R, lW)
        K = int(np.log2(R)) + 1
        print(name)
        print("  largest mode in [2^k,2^(k+1)):      ", " ".join("%9d" % k for k in range(K)))
        print("  increments with cancellation:       ", " ".join("%9.2e" % x for x in S[:K]))
        print("  increments without the cancellation:", " ".join("%9.2e" % x for x in Sabs[:K]))
        print("  total with cancellation %.4f" % S.sum())
