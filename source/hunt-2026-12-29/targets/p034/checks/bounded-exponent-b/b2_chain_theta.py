r"""The chain of [M] 3.1 with a general constant theta in place of 4*Omega, so that the maximiser W_j is often larger than p_j W_{j-1}:
   (ii)  |A cap (U \ W_j)| <= theta K log|U/W_j|,   (iii) log|W_j/p_jW_{j-1}| <= log|W_j|/theta,
   (iv') q_i W_j in W_{j+i},  log|W_{j+i}/q_iW_j| <= (i/theta) log|W_j|.
And the construction of [S] Lemma 2 with a general constant M:  (b) with M,  (2.2) with M,  log|V^+/V_i| <= d/M.
"""
import math
import random
from abgroup import Group, SMALL, size, factor
from b1_chain_lib import dense_subset, between

random.seed(2)
TOL = 1e-9
st = {"sets": 0, "steps": 0, "nontrivial": 0, "S_steps": 0, "S_nontrivial": 0, "S_found": 0}

for mods in SMALL:
    G = Group(mods)
    subs = G.subgroups()
    for trial in range(200 if G.n <= 36 else 60):
        kind = random.randrange(4)
        q = random.random()
        if kind == 0:
            A0 = sum(1 << a for a in range(1, G.n) if random.random() < q)
        elif kind == 1:
            U = random.choice(subs)
            A0 = sum(1 << a for a in range(1, G.n) if random.random() < (0.9 if U >> a & 1 else 0.3 * q))
        else:
            A0 = 0
            for _ in range(random.randrange(1, 4)):
                U = random.choice(subs)
                a = random.randrange(G.n)
                for u in G.members(U):
                    if random.random() < 0.9:
                        A0 |= 1 << G.addt[a][u]
            for a in range(G.n):
                if random.random() < 0.1 * q:
                    A0 |= 1 << a
            A0 &= ~1
        if not A0:
            continue
        A, W = dense_subset(G, A0)
        d = math.log(size(W))
        K = size(A) / d
        st["sets"] += 1
        for N in {G.exp, 2 * G.exp}:
            pr = factor(N)
            random.shuffle(pr)
            Om = len(pr)
            for theta in (0.3, 0.6, 1.0, 1.3, 2.0, 3.0):
                chain = [W]
                for j in range(1, 2 * Om + 1):
                    p = pr[(j - 1) % Om]
                    prev = chain[-1]
                    pW = G.times(p, prev)
                    c = between(G, pW, prev)
                    val = {U: size(A & U) - theta * K * math.log(size(U) / size(pW)) for U in c}
                    m = max(val.values())
                    Wj = random.choice([U for U in c if val[U] > m - TOL])
                    for U in between(G, Wj, prev):
                        assert size(A & U & ~Wj) <= theta * K * math.log(size(U) / size(Wj)) + TOL
                    assert math.log(size(Wj) / size(pW)) <= math.log(size(Wj)) / theta + TOL
                    st["steps"] += 1
                    st["nontrivial"] += Wj != pW
                    chain.append(Wj)
                for j0 in range(Om + 1):
                    qq = 1
                    for i in range(Om + 1):
                        if i:
                            qq *= pr[(j0 + i - 1) % Om]
                        qW = G.times(qq, chain[j0])
                        assert chain[j0 + i] & qW == qW
                        assert math.log(size(chain[j0 + i]) / size(qW)) <= i / theta * math.log(size(chain[j0])) + TOL
            for M in (0.5, 1.0, 1.5, 2.0, 3.0, 5.0):
                Wi, T, cur = W, 1, W
                for i in range(1, Om + 1):
                    p = pr[i - 1]
                    Wi = G.times(p, Wi)
                    V = G.sumset(Wi, T)
                    assert cur & V == V and V & G.times(p, cur) == G.times(p, cur)
                    c = between(G, V, cur)
                    val = {U: size(A & U & ~V) - M * K * math.log(size(U) / size(V)) for U in c}
                    m = max(val.values())
                    Vp = random.choice([U for U in c if val[U] > m - TOL])
                    assert math.log(size(Vp) / size(V)) <= d / M + TOL
                    st["S_steps"] += 1
                    st["S_nontrivial"] += Vp != V
                    if 2 * size(A & cur & ~Vp) >= size(A & cur):
                        assert Vp != cur
                        for Y in between(G, Vp, cur):
                            assert size(A & Y & ~Vp) <= M * K * math.log(size(Y) / size(Vp)) + TOL
                        assert size(A & cur & ~Vp) >= 2.0 ** -i * K * d - TOL
                        st["S_found"] += 1
                        break
                    ys, t = [], V
                    for y in G.members(Vp):
                        if not (t >> y & 1):
                            ys.append(y)
                            t = G.join1(t, y)
                    # the y's form a basis of V^+/V over F_p
                    assert size(Vp) == size(V) * p ** len(ys)
                    T = G.gen(ys, T)
                    assert G.sumset(Wi, T) == Vp
                    assert math.log(size(T)) <= i * math.log2(N) / M * d + TOL
                    assert size(A & Vp) >= 2.0 ** -i * K * d - TOL
                    cur = Vp
print(st)
