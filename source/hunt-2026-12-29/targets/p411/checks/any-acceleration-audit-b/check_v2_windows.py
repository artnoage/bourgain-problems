# Exact integer check of the window systems of 6.1 and of (6.2),
# for box ends at every distance >= 32*kappa from the centres (the range allowed by Lemma 6.4 in version 2).
# Illustration only; the proof of (6.2) was checked by hand.
import random


def windows(a0, b0, C, kap, jl, jr):
    C = sorted(C)
    W = []  # (left, right, kind)
    for c, cp in zip(C, C[1:]):
        if cp - c >= 32 * kap:
            i = 0
            while 2 * (2 ** (i + 3)) * kap <= cp - c:
                W.append((c + 2 ** i * kap, c + 2 ** (i + 3) * kap, "in"))
                W.append((cp - 2 ** (i + 3) * kap, cp - 2 ** i * kap, "in"))
                i += 1
            k = -((-(cp - c)) // 16)
            W.append((c + k, cp - k, "in"))
    c = C[-1]
    i = 0
    while 2 * (2 ** (i + 3)) * kap <= b0 - c:
        W.append((c + 2 ** i * kap, c + 2 ** (i + 3) * kap, "in"))
        i += 1
    W.append((c - ((-(b0 - c)) // 16), b0 - jr, "r"))
    c = C[0]
    i = 0
    while 2 * (2 ** (i + 3)) * kap <= c - a0:
        W.append((c - 2 ** (i + 3) * kap, c - 2 ** i * kap, "in"))
        i += 1
    W.append((a0 + jl, c + ((-(c - a0)) // 16), "l"))
    return W


def check(a0, b0, C, kap, jl, jr):
    W = windows(a0, b0, C, kap, jl, jr)
    lo, hi = a0 + jl, b0 - jr
    for a, b, _ in W:
        assert lo <= a <= b <= hi
        assert b - a + 1 >= kap
        assert not any(a <= c <= b for c in C)
    for n in range(lo, hi + 1):
        d = min(abs(n - c) for c in C)
        if d < 16 * kap:
            continue
        ok = False
        for a, b, kind in W:
            if a <= n <= b and b - a + 1 <= 8 * d:
                left = 4 * (n - a) >= d or kind == "l"
                right = 4 * (b - n) >= d or kind == "r"
                if left and right:
                    ok = True
                    break
        assert ok, (a0, b0, C, kap, jl, jr, n, d)
    return len(W)


random.seed(1)
count = 0
for kap in range(1, 8):
    for m in range(1, 6):
        for _ in range(250):
            gaps = [random.choice([random.randint(1, 40 * kap), random.randint(28 * kap, 36 * kap),
                                   random.randint(1, 600 * kap)]) for _ in range(m - 1)]
            C = [0]
            for g in gaps:
                C.append(C[-1] + g)
            shift = random.choice(C)
            C = [c - shift for c in C]
            dl = random.choice([32 * kap, 32 * kap + 1, 32 * kap + 2, 40 * kap, random.randint(32 * kap, 700 * kap)])
            dr = random.choice([32 * kap, 32 * kap + 1, 32 * kap + 2, 40 * kap, random.randint(32 * kap, 700 * kap)])
            for jl in (0, 1):
                for jr in (0, 1):
                    check(C[0] - dl, C[-1] + dr, C, kap, jl, jr)
                    count += 1
print("configurations checked:", count, "- all properties of 6.1 and (6.2) hold")
