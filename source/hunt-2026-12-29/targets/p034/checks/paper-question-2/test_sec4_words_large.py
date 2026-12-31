"""Final families of Section 4.4 with several elements, in groups of larger rank (composite exponents included)."""
import random

from abgroup import AbGroup
from test_sec4_words import analyse, final_family


def main():
    rng = random.Random(99)
    settings = [([2] * 6, 2, 5), ([4, 4, 4], 2, 3), ([3] * 4, 3, 4), ([4, 4, 2, 2], 2, 4), ([9, 3, 3], 3, 3), ([8, 4, 2], 2, 3),
                ([12, 12], 2, 2), ([5, 5, 5], 5, 3)]
    hist = {}
    bad = cases = 0
    for orders, p, rank in settings:
        g = AbGroup(orders)
        everything = frozenset(range(g.size))
        low = g.scaled(p, everything)
        for _ in range(40):
            # W1 = pW, or pW enlarged by one element: a layer W/W1 of large rank
            W1 = low if rng.random() < 0.6 else g.join(low, rng.randrange(g.size))
            pool = sorted(everything - W1)
            if not pool:
                continue
            E = rng.sample(pool, min(len(pool), rng.randint(rank + 4, 40)))
            S = E[: rng.randint(1, rank + 1)]
            ok, L, B, words, full = analyse(g, W1, E, S, p)
            cases += 1
            bad += not ok
            for _ in range(6):
                ok, m = final_family(g, W1, E, L, B, words, p, rng)
                hist[m] = hist.get(m, 0) + 1
                bad += not ok
    print(f"larger rank: {cases} cases, failures: {bad}, number of final families by size m: {dict(sorted(hist.items()))}")


if __name__ == "__main__":
    main()
