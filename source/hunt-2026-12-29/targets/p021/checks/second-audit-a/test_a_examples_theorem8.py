"""Test A (exact): w*-continuous projections of norm one with range z^j (H^inf o z^n).

a(w) = sum_{|l|<=d} a_l w^l >= 0 is |r|^2 for a polynomial r with rational coefficients, a_0 = 1/n.
Q h(w) = sum_{k<n} a(w e^k) h(w e^k),                          deg a <= n-1,   e = exp(2 pi i/n)
P h(w) = w^j sum_{k<n} conj((w e^k)^j) a(w e^k) h(w e^k),        deg a <= n-1-j
On monomials: P z^m = n sum_{l : n | l+m-j} a_l z^{l+m}.  All arithmetic below is exact (Fractions).

Checked: P maps z^m, m >= 0, into nonnegative powers; P^2 = P; the range is span{z^{j+nk}};
sum_k a(w e^k) = 1, so ||P|| <= 1 (weights are >= 0 because a = |r|^2);
formula (3) of the text, P(h f) = q_h f for f in the range, with q_h = Q h (same weight a).
Counter-check: with deg a = n - j (one too large) P does not map H^inf into H^inf.
"""
from fractions import Fraction as Fr
import random


def weight(n, d, rng):
    while True:
        r = [Fr(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(d + 1)]
        s = sum(x * x for x in r)
        if s != 0 and (d == 0 or (r[0] != 0 and r[-1] != 0)):
            break
    a = {}
    for i, x in enumerate(r):
        for k, y in enumerate(r):
            a[i - k] = a.get(i - k, 0) + x * y
    return {l: v / (n * s) for l, v in a.items() if v != 0}


def add(p, q, c=1):
    out = dict(p)
    for m, v in q.items():
        out[m] = out.get(m, 0) + c * v
    return {m: v for m, v in out.items() if v != 0}


def mul(p, q):
    out = {}
    for m, v in p.items():
        for k, w in q.items():
            out[m + k] = out.get(m + k, 0) + v * w
    return {m: v for m, v in out.items() if v != 0}


def apply(n, j, a, p):
    out = {}
    for m, v in p.items():
        for l, w in a.items():
            if (l + m - j) % n == 0:
                out[l + m] = out.get(l + m, 0) + n * w * v
    return {m: v for m, v in out.items() if v != 0}


def main():
    rng = random.Random(20261231)
    checked = 0
    for n in range(2, 7):
        for j in range(0, n):
            d = n - 1 - j
            for _ in range(20):
                a = weight(n, d, rng)
                # sum over the fibre: only frequencies divisible by n survive
                assert {l: n * v for l, v in a.items() if l % n == 0} == {0: Fr(1)}
                for m in range(0, 4 * n):
                    img = apply(n, j, a, {m: Fr(1)})
                    assert all(k >= 0 and (k - j) % n == 0 for k in img)
                    assert apply(n, j, a, img) == img
                for k in range(4):
                    e = {j + n * k: Fr(1)}
                    assert apply(n, j, a, e) == e
                # formula (3): P(hf) = q_h f, q_h = Q h
                h = {m: Fr(rng.randint(-3, 3)) for m in range(6)}
                f = {j + n * k: Fr(rng.randint(-3, 3)) for k in range(3)}
                h = {m: v for m, v in h.items() if v}
                f = {m: v for m, v in f.items() if v}
                q_h = apply(n, 0, a, h)
                assert apply(n, j, a, mul(h, f)) == mul(q_h, f)
                assert all(k >= 0 for k in q_h)
                checked += 1
            bad = weight(n, d + 1, rng)
            lead = [apply(n, j, bad, {m: Fr(1)}) for m in range(0, n)]
            neg = any(k < 0 for img in lead for k in img)
            if j < n:
                assert neg, (n, j)
    print("Test A passed:", checked, "exact cases, n = 2..6, j = 0..n-1; the counter-check (degree one too large) fails as expected")


if __name__ == "__main__":
    main()
