"""T1: transport along an orbit: (1.2), (4.2), (4.3), and the chain of identities in Step 1 of Lemma 5.4,
for random words of strongly contracting similarities of R^4 (letters g(x)=p+lam O J(x-q)).
All errors are compared with r^{number of letters}."""
from geom import *


def random_letters(m, lam):
    """letters with separated poles: |p_g - q_h| >= 0.3 for all g,h"""
    ls = []
    while len(ls) < m:
        p, q = rvec(0.5), rvec(0.5)
        ok = nrm(p - q) > 0.4 and all(nrm(p - h.q) > 0.4 and nrm(q - h.p) > 0.4 for h in ls)
        if ok:
            ls.append(G(p, q, lam, rand_orth()))
    return ls


def path(ls, n):
    return [ls[rnd.randrange(len(ls))] for _ in range(n)]


def orbit(word, y):
    """y_i, i=0..n ; x_i, i=0..n-1"""
    n = len(word)
    ys = [y]
    for e in word:
        ys.append(e.inv()(ys[-1]))
    xs = [None] * n
    xs[n - 1] = word[n - 1].p
    for i in range(n - 2, -1, -1):
        xs[i] = word[i](xs[i + 1])
    return ys, xs


def planes_along(word, ys, i0, U, imin, imax):
    """values U_i at y_i for imin<=i<=imax from the value U at i0, by (4.1) U_i=oo(e_{i+1},y_{i+1})U_{i+1}"""
    vals = {i0: U}
    for i in range(i0 - 1, imin - 1, -1):
        vals[i] = apply(word[i].oo(ys[i + 1]), vals[i + 1])
    for i in range(i0 + 1, imax + 1):
        vals[i] = apply(word[i - 1].oo(ys[i]).T, vals[i - 1])
    return vals


if __name__ == "__main__":
    lam = mp.mpf("1e-3")
    ls = random_letters(4, lam)
    n = 14
    worst = 0
    worst42 = 0
    for trial in range(12):
        w = path(ls, n)
        y = rvec(0.5)
        while nrm(y - w[0].p) < 0.4:
            y = rvec(0.5)
        ys, xs = orbit(w, y)
        j = rnd.choice([1, 2, 3])
        U = orth([rvec() for _ in range(j)])
        i0 = 7
        vals = planes_along(w, ys, i0, U, 2, 11)
        xv = {i: apply(Rf(xs[i] - ys[i]), vals[i]) for i in vals}
        # (4.2)
        for i in range(2, 11):
            a = apply(w[i].oo(xs[i + 1]), xv[i + 1])
            worst42 = max(worst42, dsub(a, xv[i], 4))
        # (4.3)
        for i in range(2, 9):
            for i2 in range(i + 1, 12):
                g = prod(w[i:i2])
                err = dsub(xv[i], apply(g.O, vals[i2]), 4)
                worst = max(worst, err / lam ** (i2 - i))
    print("(4.2) max error:", mp.nstr(worst42, 3))
    print("(4.3) max error / lam^(i'-i):", mp.nstr(worst, 5), "  (contraction ratio of a letter ~ lam*C)")

    # Step 1 of Lemma 5.4: n(q_l,RR) versus O_l^{-1} O_m b, word m = l k
    worst = 0
    for trial in range(12):
        a_, k_ = 4, 4
        w = path(ls, a_ + k_)
        lw, kw = prod(w[:a_]), prod(w[a_:])
        m = mul(lw, kw)
        R1, R2 = path(ls, 5), path(ls, 5)
        if R1[0] is R2[0]:
            continue
        pR, pRb = prod(R1).p, prod(R2).p
        b = J(pR - m.q) - J(pRb - m.q)
        xc = kw(pR)
        t = kw.O * (J(pR - kw.q) - J(pRb - kw.q))
        nvec = Rf(xc - lw.q) * t
        err = dsub([lw.O * nvec], [m.O * b], 4)
        worst = max(worst, err / lam ** 4)
    print("Step 1 (5.4): max d(O_l n(q_l,RR), O_m R b)/lam^4:", mp.nstr(worst, 5))
