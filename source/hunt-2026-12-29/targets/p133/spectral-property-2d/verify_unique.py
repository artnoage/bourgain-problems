#!/usr/bin/env python3
"""
verify_unique.py -- certificate for Section 8 of SPECTRAL-PROPERTY-2D.md (uniqueness of the ground state; ball arithmetic).

For lam in [0,1/2] let w = w_lam solve  w'' + w'/s - lam w + w^3 = 0,  w(0) = 1, w'(0) = 0,  let z = dw/dlam, i.e.
      z'' + z'/s = (lam - 3 w^2) z + w,  z(0) = z'(0) = 0,          and  h = w'^2/2 - lam w^2/2 + w^4/4.
The program covers [0,1/2] by closed intervals and proves on each of them, at the single point s = 4:
      (a)  lam in [0,1/20]:     w(4) < 0;
      (b)  lam in [1/20,1/4]:   w(4)^2 < lam/3,  z(4) > 0,  z'(4) > 0;
      (c)  lam in [1/4,1/2]:    h(4) < 0.
By Lemma 14 this implies that u'' + u'/r - u + u^3 = 0, u'(0) = 0 has at most one positive solution with u -> 0 at infinity.
A reader who quotes Kwong's uniqueness theorem does not need this program.
The functions Step, conv, disc_bounds_Q, check are those of verify_sp2.py.  The last line is PASS or FAIL; exit status 0 only for PASS.
"""
import sys
import time
from flint import arb, fmpq, ctx
from verify_sp2 import CHECKS, FAILED, Step, check, conv, disc_bounds_Q

S_END = fmpq(4)
N = 26
RANGES = (("a", fmpq(0), fmpq(1, 20)), ("b", fmpq(1, 20), fmpq(1, 4)), ("c", fmpq(1, 4), fmpq(1, 2)))
START = fmpq(1, 160)                                             # first length of the intervals for lam; halved if necessary


def integrate(lam):
    """Enclosures of w, w', z, z' at s = 4, for all lam in the ball (0 <= lam <= 1)."""
    r, w, dw, z, dz = fmpq(0), arb(1), arb(0), arb(0), arb(0)
    while r < S_END:
        vr = fmpq(1, 2)
        while True:                                              # bounds on the disc: Lemma 8 (|lam| <= 1)
            B = disc_bounds_Q(r, vr, w, dw)
            if B is not None:
                M, _, kap = B
                v = arb(vr)
                q = v*v*kap*(1+3*M*M)
                if q <= fmpq(1, 2):
                    break
            vr = vr/2
        Mz = ((z.abs_upper()+v*kap*dz.abs_upper()+v*v*kap*M)/(1-q)).upper()
        h = min(vr/4, S_END-r)
        st = Step(r, h, vr, N)
        a, b, sq, F, G = [w, dw], [z, dz], [], [], []
        for n in range(N-1):
            sq.append(conv(a, a, n))
            F.append(lam*a[n]-conv(a, sq, n))
            G.append(lam*b[n]+a[n]-3*conv(sq, b, n))
            a.append(st.next_coefficient(a, F, n, 1))
            b.append(st.next_coefficient(b, G, n, 1))
        w, dw = st.end(a, M)
        z, dz = st.end(b, Mz)
        r = r+h
    return w, dw, z, dz


def verify(kind, lo, hi):
    """True if the claim is certified for all lam in [lo,hi].  Also returns a certified margin (an exact number, for printing)."""
    mid, rad = (lo+hi)/2, (hi-lo)/2
    dev = arb(0, arb(rad).upper())                               # lam - mid
    lam = arb(lo).union(arb(hi))
    try:
        w, dw, z, dz = integrate(lam)
    except (ArithmeticError, ValueError):
        return False, None
    wc, dwc, _, _ = integrate(arb(mid))
    w4, dw4 = wc+dev*z, dwc+dev*dz                               # mean value theorem in lam
    if kind == "a":
        ok, margin = w4 < 0, (-w4).lower()
    elif kind == "b":
        a, b, c = lam/3-w4*w4, z, dz
        ok, margin = a > 0 and b > 0 and c > 0, min(x.lower() for x in (a, b, c))
    else:
        hc = dwc**2/2-arb(mid)*wc**2/2+wc**4/4
        dh = dw4*dz-w4*w4/2-lam*w4*z+w4**3*z                     # dh/dlam
        H = hc+dev*dh
        ok, margin = H < 0, (-H).lower()
    return bool(ok), margin


def main():
    t0 = time.time()
    ctx.prec = 100
    print(__doc__.split("\n")[1])
    claims = {"a": "w(4) < 0", "b": "w(4)^2 < lam/3, z(4) > 0, z'(4) > 0", "c": "h(4) < 0"}
    for kind, lo, hi in RANGES:
        todo, count, worst, pos = [], 0, None, lo
        while pos < hi:
            todo.append((pos, min(pos+START, hi)))
            pos = min(pos+START, hi)
        todo.reverse()
        covered = lo                                             # the claims hold on [lo, covered]
        while todo:
            a, b = todo.pop()
            ok, margin = verify(kind, a, b)
            if ok:
                if a != covered:
                    raise ArithmeticError("gap in the covering")
                covered, count = b, count+1
                worst = margin if worst is None or margin < worst else worst
            elif b-a < fmpq(1, 10**6):
                break                                            # not certified: covered < hi
            else:
                todo += [((a+b)/2, b), (a, (a+b)/2)]
        check(covered == hi, f"({kind}) {claims[kind]} for all lam in [{lo},{hi}]   "
                             f"({count} intervals, smallest margin {worst.str(3) if worst is not None else None})")
    print(f"{'PASS' if not FAILED else 'FAIL'}: {len(CHECKS)} checks, {len(FAILED)} failed")
    print(f"python {sys.version.split()[0]}, CPU {time.process_time():.1f} s, wall {time.time()-t0:.1f} s", file=sys.stderr)
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
