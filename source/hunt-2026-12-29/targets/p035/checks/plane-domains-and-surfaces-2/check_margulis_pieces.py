"""Finding on Section 8, item 4 (curvature -1): in H^2/<g> the pieces described in AUDIT-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md are
isometric to subsets of H^2, i.e. d(z, g^k w) >= d(z, w) for all k and all z, w in one piece.
Floating point check; the proof is in AUDIT-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md."""
import math, random
rng = random.Random(3)

def cd(z, w):
    return 1 + abs(z - w) ** 2 / (2 * z.imag * w.imag)

worst = {}
for _ in range(200000):
    kind = rng.choice(['parabolic', 'hyperbolic', 'glide'])
    if kind == 'parabolic':
        half = rng.choice([0, .5])
        z, w = [complex(half + rng.random() / 2, math.exp(rng.uniform(-6, 6))) for _ in range(2)]
        g = lambda u, k: u + k
    else:
        L = math.exp(rng.uniform(-6, 2))
        half = rng.choice([0, .5])
        lo, hi = rng.choice([(0, math.pi / 2), (math.pi / 2, math.pi)]) if kind == 'glide' else (0, math.pi)
        z, w = [math.exp((half + rng.random() / 2) * L) * complex(math.cos(t), math.sin(t))
                for t in (rng.uniform(lo + 1e-3, hi - 1e-3) for _ in range(2))]
        if kind == 'hyperbolic':
            g = lambda u, k: u * math.exp(k * L)
        else:
            g = lambda u, k: (u if k % 2 == 0 else -u.conjugate()) * math.exp(k * L)
    m = min(cd(z, g(w, k)) - cd(z, w) for k in range(-6, 7) if k)
    worst[kind] = min(worst.get(kind, 9e9), m / cd(z, w))
print('min over all samples of (cosh d(z,g^k w) - cosh d(z,w))/cosh d(z,w), k != 0:', worst)
assert all(v > -1e-9 for v in worst.values())
print('OK')
