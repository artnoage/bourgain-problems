#!/usr/bin/env python3
"""Lemma 7.1 / 7.2: test of the choice of the direction e_i - e_i' and of the size of the error terms.

For integer vectors k on Z_N = {-N..N} (all modes active, case (2)), or with a window A_n = {<j> < w} (cases (1), (3)),
we follow the rule of the text literally:
   i   = active mode in supp k with |k_i| <i>^(1/2) maximal,
   i'  = as in case (1) or (2),
and compute
   E1 = sum_j |k_j| (1/d_ij + 1/d_i'j),   E2 = (1/<i> + 1/<i'>) sum_j |k_j|/<j>
divided by |k_i - k_i'|.  The proof needs that this quotient is bounded by an ABSOLUTE constant (case (2)), or by
C (1 + K/w) (case (1)).
We also test my second proof (l^2 directions).
"""
import math, random, itertools
from fractions import Fraction as Fr


def br(j):
    return max(1, abs(j))


def d(i, j):
    return 1 if i == j else max(br(i), br(j))


def case2(k, N):
    """k: dict on -N..N with sum 0, k != 0.  Returns (i, i', ratio)."""
    modes = range(-N, N+1)
    S = [j for j in modes if k.get(j, 0) != 0]
    i = max(S, key=lambda j: (abs(k[j])*math.sqrt(br(j)), -j))
    cand = [j for j in modes if j != i and 100*br(j) >= br(i) and (k[i]*k.get(j, 0) <= 0 or 2*abs(k.get(j, 0)) <= abs(k[i]))]
    if not cand:
        return i, None, None
    best_worst = 0.0
    # the proof allows ANY such i'; take the worst one
    for ip in cand:
        dk = abs(k[i]-k.get(ip, 0))
        assert 2*dk >= abs(k[i]) and abs(k.get(ip, 0)) <= dk
        E1 = sum(abs(k[j])*(1/d(i, j)+1/d(ip, j)) for j in S)
        E2 = (1/br(i)+1/br(ip))*sum(abs(k[j])/br(j) for j in S)
        best_worst = max(best_worst, (E1+E2)/dk)
    return i, cand[0], best_worst


def random_k(rng, N, style):
    k = {}
    if style == 0:      # sparse small
        n = rng.randint(2, 8)
        for _ in range(n):
            j = rng.randint(-N, N)
            k[j] = k.get(j, 0)+rng.choice([-1, 1])*rng.randint(1, 3)
    elif style == 1:    # full support, slowly varying positive profile, compensated at one or two places
        c = rng.randint(1, 60)
        a = rng.choice([0, 0.25, 0.5, 0.75, 1.0])
        for j in range(-N, N+1):
            k[j] = max(1, round(c*(N/br(j))**a))*(1 if rng.random() < 0.98 else -1)
    elif style == 2:    # positive for |j| <= x, negative outside
        x = rng.randint(1, N)
        c = rng.randint(1, 50)
        for j in range(-N, N+1):
            k[j] = round(c*(N/br(j))**0.5)*(1 if br(j) <= x else -1)
    else:               # random signs, full support, critical profile
        c = rng.randint(1, 50)
        for j in range(-N, N+1):
            k[j] = round(c*(N/br(j))**0.5*rng.random())*rng.choice([-1, 1])
    # repair the sum
    tot = sum(k.values())
    j0 = rng.randint(-N, N)
    k[j0] = k.get(j0, 0)-tot
    if rng.random() < 0.5:
        # spread the correction over many places
        tot = k[j0]
        k[j0] = 0
        js = list(range(-N, N+1))
        q, r = divmod(abs(tot), len(js))
        sg = 1 if tot > 0 else -1
        for t, j in enumerate(js):
            k[j] = k.get(j, 0)+sg*(q+(1 if t < r else 0))
    k = {j: v for j, v in k.items() if v != 0}
    return k


def exhaustive_small():
    """all k with sum 0 for N = 1, 2 and |k_j| <= 3 : existence of i'"""
    bad = 0
    cnt = 0
    for N, B in ((1, 6), (2, 3)):
        modes = list(range(-N, N+1))
        for vals in itertools.product(range(-B, B+1), repeat=len(modes)):
            if sum(vals) != 0 or not any(vals):
                continue
            k = {j: v for j, v in zip(modes, vals) if v}
            i, ip, r = case2(k, N)
            cnt += 1
            if ip is None:
                bad += 1
    print("exhaustive N=1,2:", cnt, "vectors, without admissible i':", bad)


def second_proof(k, N, w=None):
    """l^2 directions. returns quotient (error with constant 1)/(main term) and 1-norm/main."""
    act = [j for j in range(-N, N+1) if (w is None or br(j) < w)]
    a = {j: k.get(j, 0) for j in act}
    if w is None:
        xi = dict(a)
    else:
        mean = sum(a.values())/len(act)
        xi = {j: a[j]-mean for j in act}
    main = sum(k.get(j, 0)*xi[j] for j in act)
    S = [j for j in k if k[j]]
    X = [h for h in act if abs(xi[h]) > 0]
    err = sum(abs(k[j])*sum(abs(xi[h])/d(h, j) for h in X) for j in S)
    err += sum(abs(k[j])/br(j) for j in S)*sum(abs(xi[h])/br(h) for h in X)
    return err/main, sum(abs(x) for x in xi.values())/main


def main():
    rng = random.Random(11)
    exhaustive_small()
    for N in (1, 2, 5, 20, 100, 101, 150, 400):
        mx = 0.0
        noip = 0
        mx2 = 0.0
        l1 = 0.0
        T = 400 if N <= 150 else 60
        n = 0
        for _ in range(T):
            k = random_k(rng, N, rng.randint(0, 3))
            if not k:
                continue
            assert sum(k.values()) == 0
            n += 1
            i, ip, r = case2(k, N)
            if ip is None:
                noip += 1
                print("NO i' for", k)
                continue
            mx = max(mx, r)
            e, l = second_proof(k, N)
            mx2 = max(mx2, e)
            l1 = max(l1, l)
        print("case 2, N=%4d: %d vectors, no i': %d, max (E1+E2)/|k_i-k_i'| = %.1f ; second proof: max err/main = %.2f, max |xi|_1/main = %.3f"
              % (N, n, noip, mx, mx2, l1))
    # case (1): window of active modes with w >= 32 K
    for K, w in ((2, 64), (4, 128), (8, 256), (12, 400)):
        N = 3*w
        mx = 0.0
        mx2 = 0.0
        l1 = 0.0
        for _ in range(150):
            # random k with |k| <= K, at least one active mode
            k = {}
            left = K
            act = rng.randint(-w+1, w-1)
            k[act] = rng.choice([-1, 1])
            left -= 1
            while left > 0:
                j = rng.choice([rng.randint(-N, N), rng.randint(-5, 5), rng.randint(-w+1, w-1)])
                k[j] = k.get(j, 0)+rng.choice([-1, 1])
                left -= 1
            k = {j: v for j, v in k.items() if v}
            S = [j for j in k if br(j) < w]
            if not S:
                continue
            i = max(S, key=lambda j: abs(k[j])*math.sqrt(br(j)))
            cand = [j for j in range(-w+1, w) if k.get(j, 0) == 0 and 2*br(j) >= br(i)]
            assert cand
            for ip in cand:
                E1 = sum(abs(k[j])*(1/d(i, j)+1/d(ip, j)) for j in k)
                E2 = (1/br(i)+1/br(ip))*sum(abs(k[j])/br(j) for j in k)
                mx = max(mx, (E1+E2)/abs(k[i]))
            e, l = second_proof(k, N, w)
            mx2 = max(mx2, e)
            l1 = max(l1, l)
        print("case 1, K=%3d w=%4d: max quotient %.2f ; second proof: max err/main = %.2f, max |xi|_1/main = %.3f (<= 4 claimed)" % (K, w, mx, mx2, l1))


def lemma72():
    """second proof of Lemma 7.2: xi = k - 2 p e_i', main = |k|^2 + 2 p^2, all errors <= C (|k|^2 + p^2)"""
    rng = random.Random(5)
    mx = 0.0
    l1 = 0.0
    for N in (5, 50, 300):
        for _ in range(200):
            style = rng.randint(0, 2)
            k = {}
            x = rng.randint(1, N-1)
            for j in range(-x, x+1):
                if style == 0:
                    k[j] = rng.choice([0, 0, 0, 1, -1])
                elif style == 1:
                    k[j] = rng.randint(1, 3)
                else:
                    k[j] = round(3*math.sqrt(x/br(j)))*rng.choice([1, 1, 1, -1])
            k = {j: v for j, v in k.items() if v}
            if not k:
                continue
            ip = N
            p = sum(k.values())
            xi = dict(k)
            xi[ip] = -2*p
            if p == 0:
                xi.pop(ip)
            mainterm = sum(v*v for v in k.values())+2*p*p
            err = sum(abs(k[j])*sum(abs(xi[h])/d(h, j) for h in xi) for j in k)           # Hessian part on k
            err += abs(p)*sum(abs(xi[h])/br(h) for h in xi)                                 # d_m d_h on p Omega_*
            err += abs(p)*(sum(abs(k[j])/br(j) for j in k)+abs(p))                          # X_*, d_m parts
            err += (sum(abs(k[j])/br(j) for j in k)+abs(p))*sum(abs(xi[h])/br(h) for h in xi)
            mx = max(mx, err/mainterm)
            l1 = max(l1, sum(abs(v) for v in xi.values())/mainterm)
    print("Lemma 7.2, second proof: max err/main = %.2f, max |xi|_1/main = %.3f (<= 1 claimed)" % (mx, l1))


if __name__ == "__main__":
    main()
    lemma72()
