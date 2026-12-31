def q_pte(t): return {**{t + a: 1 for a in (0, 4, 7, 11)}, **{t + b: -1 for b in (1, 2, 9, 10)}}
def pte(c):
    D = {n: 2 * s for n, s in q_pte(24 * c + 1).items()}; Y = {n: 2 * s for n, s in q_pte(24 * c + 13).items()}
    k = c + 1; nu = 0
    while k % 2 == 0: k //= 2; nu += 1
    return D, Y, 24 * c + 4, c + 2 ** (nu + 1)
tm = lambda a: (-1) ** bin(a).count("1")
def tmc(j):          # valid for j<=4094
    n = lambda i: 2 * i + 1; s = 129 * j
    return {n(s + a): 2 * tm(a) for a in range(64)}, {n(s + 64 + a): 2 * tm(a) for a in range(64)}, n(s + 128), j + 1
def sub(*terms):
    out = {}
    for co, v in terms:
        for n, s in v.items(): out[n] = out.get(n, 0) + co * s
    return {n: s for n, s in out.items() if s}
