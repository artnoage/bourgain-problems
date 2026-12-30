#!/usr/bin/env python3
"""own_unique.py -- the auditor's independent validated check of (a), (b), (c) of Section 8 (uniqueness of the ground state).
Same arithmetic and same enclosure method as own_validated.py (integer intervals, variable t = log s, Picard-Lindeloef boxes on the real line,
Lagrange remainder), nothing from the programs under audit.  Unknowns: s, w, p = s w', z, y = s z' with
   w. = p,  p. = s^2 (lam w - w^3),  z. = y,  y. = s^2 ((lam-3w^2) z + w)          (. = d/dt)."""
import sys, time, types
src = open(__file__.replace("own_unique.py", "own_validated.py")).read().replace("P = 340", "P = 128")
o = types.ModuleType("ov"); exec(compile(src, "own_validated(P=128)", "exec"), o.__dict__)
from fractions import Fraction as Fr
add, sub, mul, smul, sdiv, conv, rat, mag, ball, umul, hull, inside, Model, model_product, _poly = (getattr(o, n) for n in
    "add sub mul smul sdiv conv rat mag ball umul hull inside Model model_product _poly".split())
ONE, P = o.ONE, o.P


def start(lam, D=22):
    """w, s w', z, s z' at s = 1/8 for all lam in the interval (0 <= lam <= 1)"""
    r0 = rat(1, 8)
    rp = [ONE]
    for n in range(3*D+8):
        rp.append(umul(rp[-1], r0[1]))
    q, sq = [(ONE, ONE), (0, 0)], []
    for n in range(D-1):
        sq.append(conv(q, q, n))
        q.append(sdiv(sub(mul(lam, q[n]), conv(q, sq, n)), (n+2)**2))
    qq = [conv(q, q, n) for n in range(2*D+1)]
    full = [sub(mul(lam, q[n]) if n <= D else (0, 0), conv(q, qq, n)) for n in range(3*D+1)]
    d0 = sum(-(-umul(mag(full[n]), rp[n+2])//(n+2)**2) for n in range(D-1, 3*D+1))+1
    d1 = sum(-(-umul(mag(full[n]), rp[n+2])//(n+2)) for n in range(D-1, 3*D+1))+1
    A = sum(umul(mag(x), rp[n]) for n, x in enumerate(q))+1
    e = 2*d0+1
    lip = ONE+3*umul(A+e, A+e)+3
    if not umul(rp[2], lip) <= 2*ONE:
        raise ArithmeticError
    w = Model(q, e, rp)
    pe = d1+umul(umul(rp[2], lip), e)//2+2
    p = Model([smul(n, x) for n, x in enumerate(q)], pe, rp)
    # z: linear with V = lam - 3 w^2 and inhomogeneity w
    w2, _ = model_product(w, w, D)
    V = Model([sub(lam if n == 0 else (0, 0), smul(3, w2.c[n])) for n in range(D+1)], 3*w2.e+1, rp)
    z = [(0, 0), (0, 0)]
    for n in range(D-1):
        z.append(sdiv(add(conv(V.c, z, n), q[n]), (n+2)**2))
    fz = [add(conv(V.c, z, n), q[n] if n <= D else (0, 0)) for n in range(2*D+1)]
    Az = sum(umul(mag(x), rp[n]) for n, x in enumerate(z))+1
    d0 = sum(-(-umul(mag(fz[n]), rp[n+2])//(n+2)**2) for n in range(D-1, 2*D+1))+1
    d1 = sum(-(-umul(mag(fz[n]), rp[n+2])//(n+2)) for n in range(D-1, 2*D+1))+1
    pert = umul(V.e, Az)+w.e+1
    theta = umul(rp[2], V.norm+V.e)//4+1
    if not theta < ONE:
        raise ArithmeticError
    e0 = o.udiv(d0+umul(rp[2], pert)//4+1, ONE-theta)
    e1 = d1+umul(rp[2], pert+umul(V.norm+V.e, e0))//2+2
    val = lambda c, e: add(_poly(c, r0), ball(e))
    return [r0, val(w.c, w.e), val(p.c, p.e), val(z, e0), val([smul(n, x) for n, x in enumerate(z)], e1)]


def taylor(y, lam, N):
    r, w, p, z, v = ([a] for a in y)
    r2, w2, F, H = [mul(y[0], y[0])], [], [], []
    for n in range(N):
        w2.append(conv(w, w, n))
        F.append(sub(mul(lam, w[n]), conv(w, w2, n)))
        H.append(add(sub(mul(lam, z[n]), smul(3, conv(w2, z, n))), w[n]))
        a, b = conv(r2, F, n), conv(r2, H, n)
        w.append(sdiv(p[n], n+1)); z.append(sdiv(v[n], n+1))
        p.append(sdiv(a, n+1)); v.append(sdiv(b, n+1))
        r.append(sdiv(r[n], n+1)); r2.append(sdiv(smul(2, r2[n]), n+1))
    return [r, w, p, z, v]


def box(y, lam, tau):
    st = (0, tau[1])
    image = lambda b: [add(y[i], mul(st, c[1])) for i, c in enumerate(taylor(b, lam, 1))]

    def blow(a):
        d = (a[1]-a[0])//8+(1 << 20)
        return a[0]-d, a[1]+d
    b = [blow(hull(a, c)) for a, c in zip(image(y), y)]
    for _ in range(25):
        c = image(b)
        if all(inside(x, y_) for x, y_ in zip(c, b)):
            for _ in range(3):
                c = image(c)
            return c
        b = [b_ if inside(c_, b_) else blow(hull(b_, c_)) for b_, c_ in zip(b, c)]
    return None


def integrate(lam, N=18):
    """w, p, z, y at s = 4"""
    y = start(lam)
    # t runs from log(1/8) to log 4 = log(1/8) + 5 log 2;   log 2 = log(4/3) + log(3/2) = log1p(1/3) + log1p(1/3) + log1p(1/8)
    log2 = add(smul(2, o.log1p(rat(1, 3))), o.log1p(rat(1, 8)))
    n1 = 60
    tau = sdiv(smul(5, log2), n1)
    for k in range(n1):
        parts, done = 1, 0
        t = tau
        while True:
            b = box(y, lam, t)
            if b is not None:
                break
            t, parts = sdiv(t, 2), parts*2
            if parts > 1 << 12:
                raise ArithmeticError("no box")
        for i in range(parts):
            if i:
                b = box(y, lam, t)
                if b is None:
                    raise ArithmeticError("no box")
            c, R = taylor(y, lam, N), taylor(b, lam, N+1)
            t1 = (ONE, ONE)
            for _ in range(N+1):
                t1 = mul(t1, t)
            y = [add(_poly(c[a], t), mul(R[a][N+1], t1)) for a in range(5)]
    if not (y[0][0] <= 4*ONE <= y[0][1]):
        raise ArithmeticError("end point")
    return y[1:]


def verify(kind, lo, hi):
    lam = hull(rat(lo.numerator, lo.denominator), rat(hi.numerator, hi.denominator))
    mid = (lo+hi)/2
    lm = rat(mid.numerator, mid.denominator)
    try:
        w, p, z, y = integrate(lam)
    except ArithmeticError:
        return False, None
    wc, pc, _, _ = integrate(lm)
    dev = sub(lam, lm)
    w4, p4 = add(wc, mul(dev, z)), add(pc, mul(dev, y))
    if kind == "a":
        return w4[1] < 0, -w4[1]
    if kind == "b":
        m = min(sub(sdiv(lam, 3), mul(w4, w4))[0], z[0], sdiv(y, 4)[0])
        return m > 0, m
    h = lambda w, p, l: add(sub(sdiv(mul(p, p), 32), sdiv(mul(l, mul(w, w)), 2)), sdiv(mul(mul(w, w), mul(w, w)), 4))
    dh = add(sub(sub(sdiv(mul(p4, y), 16), sdiv(mul(w4, w4), 2)), mul(lam, mul(w4, z))), mul(mul(w4, mul(w4, w4)), z))
    H = add(h(wc, pc, lm), mul(dev, dh))
    return H[1] < 0, -H[1]


def main():
    t0, ok = time.time(), True
    for kind, lo, hi in (("a", Fr(0), Fr(1, 20)), ("b", Fr(1, 20), Fr(1, 4)), ("c", Fr(1, 4), Fr(1, 2))):
        todo, pos, cnt, worst = [], lo, 0, None
        while pos < hi:
            todo.append((pos, min(pos+Fr(1, 160), hi))); pos = todo[-1][1]
        cov = lo
        todo.reverse()
        while todo:
            a, b = todo.pop()
            g, m = verify(kind, a, b)
            if g:
                assert a == cov
                cov, cnt = b, cnt+1
                worst = m if worst is None else min(m, worst)
            elif b-a < Fr(1, 10**6):
                break
            else:
                todo += [((a+b)/2, b), (a, (a+b)/2)]
        good = cov == hi
        ok = ok and good
        print(f"({kind}) certified on [{lo},{hi}]: {good}   ({cnt} intervals, smallest margin {worst/ONE if worst else None:.6f})   {time.time()-t0:.0f} s", flush=True)
    for lam in (Fr(1, 10), Fr(1, 5)):
        l = rat(lam.numerator, lam.denominator)
        print("values at s = 4 for lam =", lam, [o.show(x, 12) for x in integrate(l)])
    print("ALL CERTIFIED" if ok else "NOT CERTIFIED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
