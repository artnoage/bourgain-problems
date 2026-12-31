"""Quantitative test of Lemma 1.2 (l=1,2), Lemma 1.1(c),(d) and of [O, Lemma 4].
Adversarial choices of e: near N, near N^perp, generic, and with g = d(N,N2) near eps^(1/2)."""
from geom import *


def frakg(N, N2):
    """the four lines of [O, Lemma 4]: top singular pairs of P_{N^perp}P_{N2} and P_{N2^perp}P_N"""
    n = 4
    PN, P2 = proj(N, n), proj(N2, n)
    I = mp.eye(n)
    A = (I - PN) * P2
    Bm = (I - P2) * PN

    def top(M):
        E, Q = mp.eigsy(M.T * M)
        v = Q[:, n - 1]
        g = mp.sqrt(max(E[n - 1], 0))
        u = M * v / g
        return v, u, g

    v2, u2, g = top(A)
    v1, u1, _ = top(Bm)
    return [v1 + v2, v1 - v2, u1 + u2, u1 - u2], g


def one(l, eps, sig, mode):
    y = rvec(0.3)
    h = rvec(1)
    y1 = y + (sig / nrm(h)) * h
    N = orth([rvec(1) for _ in range(l)])
    Np = comp(N)
    z2 = J(y1 - y)
    # x = y + J(z), z = z2 + s e with 1/2 <= |z| <= 2
    rootg = {"N": mp.mpf(0), "Nsqrt": mp.sqrt(eps), "gen": mp.mpf(1)}[mode[1]]
    base = N if mode[0] == "N" else Np
    for _ in range(200):
        # e = unit vector near base with angle ~ rootg such that z = z2 + s e has norm ~ 1
        z = rvec(1)
        z = z / nrm(z) * mp.mpf(rnd.uniform(0.5, 2))
        e = z - z2
        if mode[1] == "gen":
            break
        # rotate N so that e lies in N (or N^perp) up to rootg
        e0 = e / nrm(e)
        t = comp([e0])
        k = rnd.randrange(3)
        f = orth([e0 + rootg * mp.mpf(rnd.uniform(0.2, 1.5)) * t[k]])[0]
        extra = [rvec(1) for _ in range(3)]
        full = orth([f] + extra)
        if mode[0] == "N":
            N = full[:l]
        else:
            N = full[1:1 + l]
        Np = comp(N)
        break
    x = y + J(z)
    e = (z - z2) / nrm(z - z2)
    N2ex = apply(Rf(e), N)
    # perturb by eps
    pert = orth([n_ + eps * mp.mpf("0.4") * rvec(1) / 2 for n_ in N2ex])
    N1 = apply(Rf(y1 - y), pert)
    d0 = dsub(apply(Rf(x - y), N), apply(Rf(x - y1), N1), 4)
    if d0 > eps or nrm(x - y) < 0.2 or nrm(x - y1) < 0.2:
        return None
    lines, g = frakg(N, apply(Rf(y1 - y), N1))
    di = min(distsub(V(x), [V(y), Dx(y, L), V(y1)]) for L in lines if nrm(L) > mp.mpf(10) ** -40)
    dii = distsub(V(x), [V(y)] + [Dx(y, u) for u in N] + [V(y1)])
    diii = distsub(V(x), [V(y)] + [Dx(y, u) for u in Np] + [V(y1)])
    eps1 = mp.sqrt(eps) / sig
    m = min(di, dii, diii)
    # further claims in (ii): distance Sigma - S(y,x;N), y' in S(y,x;N)
    extra = None
    if dii <= eps1:
        dS = dsub([V(y)] + [Dx(y, u) for u in N] + [V(y1)], S(y, x, N), 6)
        dy = distsub(V(y1), S(y, x, N))
        extra = max(dS, dy) / eps1
    if diii <= eps1:
        dS = dsub([V(y)] + [Dx(y, u) for u in Np] + [V(y1)], S(y, x, Np), 6)
        dy = distsub(V(y1), S(y, x, Np))
        ex2 = max(dS, dy) / eps1
        extra = ex2 if extra is None else max(extra, ex2)
    return m / eps1, extra, g


if __name__ == "__main__":
    for l in (1, 2):
        for (es, ss) in ((-6, -1), (-12, -1), (-12, -2), (-24, -3), (-40, -3)):
            eps, sig = mp.mpf(10) ** es, mp.mpf(10) ** ss
            worst, wex = 0, 0
            cnt = 0
            for mode in (("N", "N"), ("P", "N"), ("N", "Nsqrt"), ("P", "Nsqrt"), ("N", "gen")):
                for _ in range(12):
                    r = one(l, eps, sig, mode)
                    if r is None:
                        continue
                    cnt += 1
                    worst = max(worst, r[0])
                    if r[1] is not None:
                        wex = max(wex, r[1])
            print(f"l={l} eps=1e{es} sig=1e{ss}: n={cnt}  max min(i,ii,iii)/eps1 = {mp.nstr(worst, 4)}   max further claims/eps1 = {mp.nstr(wex, 4)}")
