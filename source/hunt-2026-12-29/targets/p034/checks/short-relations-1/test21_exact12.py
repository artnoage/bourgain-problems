"""
(2.1) for |A| = 10, 11, 12 by exact enumeration of ALL words n in {-1,0,1}^A (3^12 = 531441 words).

 f_chi^> = sum_{<n>=chi, |n|>k} (theta/2)^{|n|} w^n   (w_a = eps_a omega_a independent, uniform on T)
 E sum_chi |f_chi^>|^4 = sum_chi sum_s ( sum_{n1+n2=s, <n1>=<n2>=chi, |n_i|>k} (theta/2)^{|n1|+|n2|} )^2.

For fixed A and k this is a polynomial in theta/2 with nonnegative integer coefficients D_L; they are computed exactly.
Right side of (2.1): exp(F_A(theta_1^2) + theta_1^4 |A|/4 - 4k), theta_1 = sqrt3 e theta < 1, F_A from the values on the whole finite group.
Second derivation: exp(1.5 F_A(2 e^2 theta^2) + (3/8) e^4 theta^4 |A| - 4k).
"""
import numpy as np, itertools, math, sys, time
rng = np.random.default_rng(11)

def words(N):
    W = np.array(list(itertools.product((-1,0,1), repeat=N)), dtype=np.int8)
    return W

def run(name, mods, A, ks, thetas):
    """group = product of Z_m, A = list of tuples"""
    N = len(A); mods = np.array(mods, dtype=np.int64); A = np.array(A, dtype=np.int64).reshape(N, len(mods))
    W = words(N); L = np.abs(W).sum(axis=1)
    img = (W.astype(np.int64) @ A) % mods            # characters <n>
    mult = np.concatenate(([1], np.cumprod(mods[:-1])))
    chi = img @ mult
    code5 = (W.astype(np.int64)+1) @ (5**np.arange(N, dtype=np.int64))   # n1+n2 -> sum of codes is injective (digits 0..4)
    order = np.argsort(chi, kind='stable'); chi_s = chi[order]
    starts = np.flatnonzero(np.r_[True, chi_s[1:] != chi_s[:-1]]); ends = np.r_[starts[1:], len(chi_s)]
    # values of S(x) = sum Re a(x) on the dual group = product of Z_m
    grids = np.stack(np.meshgrid(*[np.arange(m) for m in mods], indexing='ij'), -1).reshape(-1, len(mods))
    S = np.zeros(len(grids))
    for a in A:
        S += np.cos(2*np.pi*((grids*a) % mods / mods).sum(axis=1))
    F = lambda t: math.log(np.mean(np.exp(t*S)))
    worst = -1e9; checks = 0; viol = 0; nrel = 0
    res = []
    # number of nontrivial relations with coefficients in {-1,0,1}: words with chi = 0
    nrel = int((chi == 0).sum()) - 1
    for k in ks:
        D = [0]*(4*N+1)
        for s, e_ in zip(starts, ends):
            idx = order[s:e_]; idx = idx[L[idx] > k]
            m = len(idx)
            if m == 0: continue
            c = code5[idx]; l = L[idx]
            key = ((c[:, None] + c[None, :])*64 + (l[:, None] + l[None, :])).ravel()
            u, cnt = np.unique(key, return_counts=True)
            sc = u >> 6; ll = u & 63
            st = np.flatnonzero(np.r_[True, sc[1:] != sc[:-1]]); en = np.r_[st[1:], len(sc)]
            # sum over s of (sum_L cnt x^L)^2
            size = en - st
            one = size == 1
            np_c = cnt[st[one]].astype(object)
            for LL, cc in zip(ll[st[one]], cnt[st[one]]):
                D[2*int(LL)] += int(cc)*int(cc)
            for a0, b0 in zip(st[~one], en[~one]):
                for i in range(a0, b0):
                    for j in range(a0, b0):
                        D[int(ll[i]+ll[j])] += int(cnt[i])*int(cnt[j])
        for th in thetas:
            lhs = math.fsum(d*(th/2)**i for i, d in enumerate(D))
            t1 = 3*math.e**2*th*th
            assert t1 < 1
            r1 = F(t1) + t1*t1*N/4 - 4*k
            r2 = 1.5*F(2*math.e**2*th*th) + 0.375*math.e**4*th**4*N - 4*k
            assert r2 <= r1 + 1e-12
            if lhs > 0:
                q = math.log(lhs) - r2
                worst = max(worst, q)
                if q > 1e-12: viol += 1
            checks += 1
    print(f"{name:34s} |A|={N:2d} |G|={int(np.prod(mods)):6d} words with sum 0: {nrel:7d}  checks {checks}, violations {viol}, max log(LHS/second bound) = {worst:.2f}", flush=True)
    return viol

ths = [0.02, 0.05, 0.1, 0.15, 0.2, 0.2123]
t0 = time.time(); bad = 0
def rnd(mods, N):
    out = set()
    while len(out) < N:
        a = tuple(int(rng.integers(0, m)) for m in mods)
        if any(a): out.add(a)
    return sorted(out)
ks = [1, 2, 3, 4, 6]
bad += run("Z_4099, 1..11", [4099], [(j,) for j in range(1, 12)], ks, ths) if '--long' in sys.argv else 0
bad += run("Z_4096 random", [4096], rnd([4096], 11), ks, ths)
bad += run("F_3^7 random (order 3)", [3]*7, rnd([3]*7, 11), ks, ths)
bad += run("Z_4^6 random", [4]*6, rnd([4]*6, 11), ks, ths)
bad += run("Z_2^5 x Z_128 random", [2]*5+[128], rnd([2]*5+[128], 11), ks, ths)
bad += run("Z_6^4 random", [6]*4, rnd([6]*4, 10), ks, ths)
P = rnd([8191], 5); P = P + [((-a[0]) % 8191,) for a in P]
bad += run("Z_8191, five pairs a,-a", [8191], P, ks, ths)
bad += run("Z_16384 random", [16384], rnd([16384], 12), [2, 4], ths)
bad += run("F_3^8 random (order 3)", [3]*8, rnd([3]*8, 12), [2, 4], ths)
bad += run("Z_2^6 x Z_9 x Z_16 random", [2]*6+[9, 16], rnd([2]*6+[9, 16], 12), [2, 4], ths)
print("violations in total:", bad, " time %.0f s" % (time.time()-t0))
