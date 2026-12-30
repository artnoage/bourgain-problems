"""Test 4: brute force for the classes.
 (i)  number of elements of L_n(c) <= |e_1|+1, for all high parts with sum |l_j| <= 2, J < j <= N
 (ii) number of classes of level n+1 inside one class of level n which contain monomials with a_n = a:  <= J'+1 (a<=2), <= (3J')^a
 (iii) quotient of the weights of the levels n+1 and n against the formula in 3.4, and the bounds 1 and 2^{-(a-2)m/5}
 (iv) L_n(0) empty."""
import numpy as np, itertools, collections, math
rng = np.random.default_rng(3)
def highparts(J, N, a):
    """all vectors (l_j)_{J<j<=N} with sum|l_j| <= a, as dict tuples"""
    js = list(range(J+1, N+1)); out = set()
    for q in range(a+1):
        for comb in itertools.combinations_with_replacement(js, q):
            for sg in itertools.product([1, -1], repeat=q):
                l = collections.Counter()
                for j, s_ in zip(comb, sg): l[j] += s_
                out.add(tuple(sorted((j, c) for j, c in l.items() if c)))
    return out
for J, J2, N in [(3, 10, 60), (5, 20, 80), (4, 30, 40)]:
    S = collections.defaultdict(list)
    for hp in highparts(J, N, 2):
        if sum(abs(c) for j, c in hp) > 2: continue
        S[(sum(c for j, c in hp), sum(j*j*c for j, c in hp))].append(hp)
    r = max((len(v)-(abs(k[1])+1), len(v), k) for k, v in S.items())
    big = max(((len(v), k) for k, v in S.items()))
    print(f"J={J} N={N}: |L_n(c)| - (|e_1|+1) max = {r[0]}; largest |L_n(c)| = {big[0]} at (q1,e1)={big[1]}; class (0,0) contains", S[(0, 0)])
    # classes of level n+1: determined by (l_j)_{J<j<=J2}, sum_{>J2} l_j, sum_{>J2} j^2 l_j
    worst = 0
    for k, v in S.items():
        cl = {(tuple(x for x in hp if x[0] <= J2), sum(c for j, c in hp if j > J2), sum(j*j*c for j, c in hp if j > J2)) for hp in v}
        worst = max(worst, len(cl))
    print(f"    a<=2: max number of classes of level n+1 in a class of level n: {worst} <= J'+1 = {J2+1}")
for J, J2, N in [(2, 5, 14), (3, 6, 12)]:
    S = collections.defaultdict(set)
    for hp in highparts(J, N, 3):
        k = (sum(c for j, c in hp), sum(j*j*c for j, c in hp))
        S[k].add((tuple(x for x in hp if x[0] <= J2), sum(c for j, c in hp if j > J2), sum(j*j*c for j, c in hp if j > J2)))
    print(f"J={J}, J'={J2}, N={N}, a=3: max number of classes {max(len(v) for v in S.values())} <= (3J')^3 = {(3*J2)**3}")
# (iii)
s = 1e-3
def test(h, eta, J, mn, n, tries=20000):
    H = lambda x: float(h(math.sqrt(x)))
    dn = math.log(2)/(5*s*eta)*mn/float(h(J)); bn1 = 0.37*dn; bn = bn1+dn     # any b_{n+1} >= 0
    w1 = w3 = -np.inf; dev = 0
    sigpp = 0.93; sig1 = sigpp-3*2.0**(-n-13)
    for _ in range(tries):
        q = rng.integers(1, 8); l = collections.Counter(); m = collections.Counter()
        for i in range(q):
            jj = int(rng.integers(1, 5*J))
            if rng.uniform() < .75: l[jj] += int(rng.choice([-1, 1]))
            else: m[jj] += 1
        if rng.uniform() < .5:
            e = sum(j*j*c for j, c in l.items()); k = int(round(math.sqrt(abs(e)))) or 1
            l[k] += -1 if e > 0 else 1
        d = collections.Counter()
        for j, c in l.items(): d[j] += abs(c)
        for j, c in m.items(): d[j] += 2*c
        d = {j: c for j, c in d.items() if c}
        if not d: continue
        e = sum(j*j*c for j, c in l.items()); a = sum(c for j, c in d.items() if j > J); mu = sum(d.values())
        Hb = H(abs(e)) if e else 0.0
        def logw(b, nn, sig, k): return s*b*Hb+s*2.0**(-nn-6)*abs(e)-2*s*b*float(h(k))+sum(s*c*(sig+b*float(h(j))) for j, c in d.items())
        for k in d:
            quo = logw(bn1, n+1, sig1, k)-logw(bn, n, sigpp, k)
            De = sum(c*float(h(j)) for j, c in d.items())+Hb-2*float(h(k))
            form = -s*dn*De-s*2.0**(-n-7)*abs(e)-s*(sigpp-sig1)*mu
            dev = max(dev, abs(quo-form)/(1+abs(quo)+s*bn*sum(c*float(h(j)) for j, c in d.items())))
            w1 = max(w1, quo)
            if a >= 3: w3 = max(w3, quo+(a-2)*mn/5*math.log(2))
    print(f"   quotient: deviation from the formula {dev:.1e}; max log(quotient) = {w1:.3e} (<=0); a>=3: max log(quotient*2^((a-2)m/5)) = {w3:.3e} (<=0)")
print("weights, (G) theta=1.5, J=11:"); test(lambda x: x**1.5, 2-2**0.75, 11.3, 1000.0, 0)
print("weights, (G) theta=1.9, J=7:"); test(lambda x: x**1.9, 2-2**0.95, 7.2, 4000.0, 1)
print("weights, (L) sigma=1.5, J=20:"); test(lambda x: math.log(math.exp(3)+x)**1.5, 0.75, 20.1, 1000.0, 0)
