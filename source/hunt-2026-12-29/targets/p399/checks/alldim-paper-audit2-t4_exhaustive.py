"""Exhaustive test of the Claim in Lemma 9.11 and of Lemma 9.8 for small J, threshold theta = 1/2 in place of 1/10 (the proof of the
Claim does not depend on the value of the threshold), for EVERY choice of the pair of every window."""
import itertools
def run(n, w0, kx, ky, theta2=(1, 2)):
    p, q = theta2
    J = range(n); ints = [(a, b) for a in J for b in range(a, n)]
    fam = lambda k: [c for r in range(1, k+1) for c in itertools.combinations(ints, r)]
    FX, FY = fam(kx), fam(ky); cnt = 0; badc = 0
    lostx = {F: frozenset(j for j in J if not any(u <= j-w0 and j <= v for u, v in F)) for F in FX}
    losty = {F: frozenset(j for j in J if not any(vp <= j and j+w0 <= up for vp, up in F)) for F in FY}
    for PX in FX:
        for PY in FY:
            L = lostx[PX] | losty[PY]
            I = {}
            for c in PX:
                for cp in PY:
                    lo, hi = max(c[0], cp[0]), min(c[1], cp[1])
                    if lo <= hi: I.setdefault((lo, hi), []).append((c, cp))
            win = [k for k in I if not any(r != k and r[0] <= k[0] and k[1] <= r[1] for r in I)]
            Lp = set(s for lo, hi in win if hi-lo+1 < w0 for s in range(lo, hi+1))
            assert len(L | Lp) <= (2*w0+1)*len(L)
            for choice in itertools.product(*[I[k] for k in win]):
                U = set(L) | Lp; bad = []
                for (lo, hi), ((u, v), (vp, up)) in zip(win, choice):
                    w = hi-lo+1
                    if w < w0: continue
                    dm, dp = lo-u, up-hi
                    if (u > 0 and q*dm < p*w) or (up < n-1 and q*dp < p*w): U |= set(range(lo, hi+1))
                    elif not (q*dm < p*w and q*dp < p*w): bad.append((lo, hi, dm, dp, w))
                for lo, hi, dm, dp, w in bad:
                    ws = p*w//q
                    Is = range(hi+1, hi+1+ws) if q*dp >= p*w else range(lo-ws, lo)
                    for i in Is:
                        assert 0 <= i < n and i in U, (PX, PY, choice, lo, hi, i)
                    badc += 1
                cnt += 1
    print(f"#J={n} w0={w0} families up to {kx}/{ky}: {cnt} systems, {badc} bad windows, no violation", flush=True)
run(6, 1, 2, 2); run(7, 1, 2, 2); run(7, 2, 2, 2); run(8, 2, 2, 2); run(5, 1, 3, 3); run(6, 1, 3, 2); run(6, 2, 3, 3)
