"""Toy model for (C.2): first order of perturbation theory.
H = sum lambda_j |q_j|^2 + mu * [ sum_{a+b=c+d} q_a q_b qbar_c qbar_d /sqrt(abcd)
                                + sum_{a+b+c=d} (q_a q_b q_c qbar_d + c.c.)/sqrt(abcd) ]
lambda_j = j + vt_j,  vt_j uniform in [-kt_j, kt_j],  kt_j = c0 exp(-a j)/(2 j),  I_j = j^{-M} exp(-2 r a j).
All monomials have p = 0 (they are slow, the map Xi of Section 3 does not remove them).
Printed (sums over lambda, relative to I_j^{1/2}, divided by mu):
  low(j)  = sum over lambda with supp in {1..j-1}
  high(j) = sum over the other lambda != -e_j
  Vsum(j) = sum over all lambda != -e_j of V_j(lambda) |q'_{j,lambda}| / I_j^{1/2}, V_j with beta_{0,j}=infinity,
            i.e. V_j(lambda) = max_{i in supp lambda} (I_j/I_i)^{1/2}  (strongest form of (C.11)).
50 digits.
"""
import random
import sys
import mpmath as mp

mp.mp.dps = 50


def run(N, a, r, M, c0, seed):
    rng = random.Random(seed)
    a, r, M, c0 = map(mp.mpf, (a, r, M, c0))
    kt = [mp.mpf(0)] + [c0 * mp.exp(-a * j) / (2 * j) for j in range(1, N + 1)]
    vt = [k * mp.mpf(rng.uniform(-1, 1)) for k in kt]
    lam = [j + vt[j] for j in range(N + 1)]
    hI = [mp.mpf(0)] + [mp.mpf(j) ** (-M / 2) * mp.exp(-r * a * j) for j in range(1, N + 1)]
    sq = [mp.mpf(0)] + [1 / mp.sqrt(j) for j in range(1, N + 1)]
    F = [dict() for _ in range(N + 1)]  # F[j][lambda] = coefficient of dP/dqbar_j at e^{i lambda theta}

    def put(j, plus, minus, val):
        # term prod_{x in plus} q_x prod_{x in minus} qbar_x ; q_x ~ e^{-i theta_x}
        l = {}
        for x in plus:
            l[x] = l.get(x, 0) - 1
        for x in minus:
            l[x] = l.get(x, 0) + 1
        key = tuple(sorted((x, c) for x, c in l.items() if c))
        F[j][key] = F[j].get(key, mp.mpf(0)) + val

    for x in range(1, N + 1):
        for y in range(1, N + 1):
            for c in range(1, N + 1):
                d = x + y - c
                if 1 <= d <= N:
                    amp = hI[x] * hI[y] * hI[c] * sq[x] * sq[y] * sq[c] * sq[d]
                    put(d, (x, y), (c,), 2 * amp)  # d/dqbar_d, two positions
                d = x + y + c
                if d <= N:
                    amp = sq[x] * sq[y] * sq[c] * sq[d]
                    put(d, (x, y, c), (), amp * hI[x] * hI[y] * hI[c])
                    # q_d qbar_x qbar_y qbar_c : derivative with respect to qbar_x (3 positions)
                    put(x, (d,), (y, c), 3 * amp * hI[d] * hI[y] * hI[c])
    rows = []
    for j in range(1, N + 1):
        low = high = Vs = mp.mpf(0)
        for key, f in F[j].items():
            if key == ((j, -1),):
                continue
            div = sum(c * lam[x] for x, c in key) + lam[j]
            q = abs(f / div) / hI[j]
            supp = [x for x, c in key]
            if all(x < j for x in supp):
                low += q
            else:
                high += q
            Vs += q * max(hI[j] / hI[x] for x in supp)
        rows.append((j, low, high, Vs))
    return rows


if __name__ == "__main__":
    for (a, r, M) in ((0.5, 4, 6), (0.5, 8, 6)):
        rows = run(36, a, r, M, 0.02, 5)
        print(f"a={a}, r={r}, M={M}, c0=0.02")
        for j, lo, hi, vs in rows:
            if j in (1, 2, 3, 4, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36):
                print(f"  j={j:2d}  low={mp.nstr(lo, 4):>12s}  high={mp.nstr(hi, 4):>12s}  Vsum={mp.nstr(vs, 4):>12s}")
