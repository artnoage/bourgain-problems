"""(A) F_2 gluing step: B independent, U a subspace, g arbitrary, words g + b_1 + ... + b_j with b_i in V_i (B = V_1 u ... u V_j).
   New letters b' = b + g (b in V_1), b' = b (other b).  Claims:  g + b_1+...+b_j = b_1' + b_2' + ... ;  if B is independent mod U then
   the letters b' satisfy at most one non-trivial relation mod U  (so discarding <= 1 letter makes them independent mod U);
   if g in U there is no relation at all.
(B) Block transfer: Lemma 6 used with a measure that lives on many disjoint free blocks: ||sum q_m|| = sum ||q_m|| for j-homogeneous q_m,
   and (rho/2)^j |int q dsigma| <= sup_t |int p^t N^t dg|  for families with relations (order 2, 3, 6 groups)."""
import numpy as np, itertools, random
random.seed(5); rng = np.random.default_rng(5)

def rank(vs):
    vs = list(vs); r = 0
    while vs:
        p = vs.pop()
        if p:
            r += 1; low = p & -p
            vs = [v ^ p if v & low else v for v in vs]
    return r
def span(vs):
    s = {0}
    for v in vs: s |= {x ^ v for x in s}
    return s
cases = {"g in U": 0, "g in U+span B": 0, "g outside": 0}
for _ in range(4000):
    n = 12
    U = [random.getrandbits(n) for _ in range(random.randint(1, 4))]; dU = rank(U)
    B = [random.getrandbits(n) for _ in range(random.randint(3, 7))]
    if rank(B) < len(B): continue
    # discard at most dim U letters so that the rest is independent mod U
    Bp = []
    for b in B:
        if rank(U+Bp+[b]) == dU+len(Bp)+1: Bp.append(b)
    assert len(B)-len(Bp) <= dU
    j = random.randint(1, 3)
    if len(Bp) < j: continue
    g = random.choice([random.choice(list(span(U))), random.getrandbits(n), random.choice(list(span(U+Bp)))])
    cl = [random.randrange(j) for _ in Bp]
    new = [b ^ g if c == 0 else b for b, c in zip(Bp, cl)]
    defect = dU+len(new)-rank(U+new)
    assert defect <= 1
    inU, inspan = g in span(U), g in span(U+Bp)
    if inU: assert defect == 0
    cases["g in U" if inU else "g in U+span B" if inspan else "g outside"] += 1
    for S in itertools.product(*[[i for i, c in enumerate(cl) if c == l] for l in range(j)]):
        w = g; wn = 0
        for i in S: w ^= Bp[i]; wn ^= new[i]
        assert w == wn
print("(A) ok", cases)

def test_block(mods, V, rho, edges):
    G = list(itertools.product(*[range(m) for m in mods])); idx = {x: i for i, x in enumerate(G)}
    X = np.array([[np.exp(2j*np.pi*sum(a*b/m for a, b, m in zip(g, x, mods))) for x in G] for g in G])
    wd = lambda n: tuple(sum(int(a)*b[k] for a, b in zip(n, V)) % mods[k] for k in range(len(mods)))
    ns = np.array(list(itertools.product((-1, 0, 1), repeat=len(V)))); j = len(edges[0])
    pts = np.array(list(itertools.product(range(5), repeat=len(V)))); w = np.exp(2j*np.pi*pts/5)
    dens = rng.random(len(pts))**3; dens /= dens.sum()
    a = rng.normal(size=len(edges))+1j*rng.normal(size=len(edges))
    q = sum(c*np.prod(w[:, list(e)], axis=1) for c, e in zip(a, edges)); I = (dens*q).sum()
    co = np.array([(dens*np.prod(w**n, axis=1)).sum() for n in ns]); W = sum((rho/2)**abs(n).sum() for n in ns if wd(n) == wd([0]*len(V)))
    best = 0; mean = 0
    for t in w:
        N = sum((rho/2)**abs(n).sum()*np.prod(t**n)*np.conj(c)*X[idx[wd(n)]] for n, c in zip(ns, co))
        p = sum(c*np.prod(t[list(e)])*X[idx[wd([1 if i in e else 0 for i in range(len(V))])]] for c, e in zip(a, edges))
        v = (p*N).mean(); best = max(best, abs(v)); mean += v/len(w)
        assert N.real.min() > -1e-9
    assert abs(mean-(rho/2)**j*I) < 1e-9 and (rho/2)**j*abs(I) <= best+1e-9
    print("(B) ok", mods, "W=%.3f" % W, "(rho/2)^j|int q|=%.4f <= sup_t=%.4f" % ((rho/2)**j*abs(I), best))
test_block((2, 2), [(1, 0), (0, 1), (1, 1)], 0.8, [(0, 1), (0, 2), (1, 2)])
test_block((3, 2), [(1, 0), (2, 1), (0, 1)], 1.0, [(0, 1), (1, 2)])
test_block((6,), [(1,), (4,), (3,)], 0.6, [(0, 1), (0, 2)])
# additivity of sup norms on disjoint blocks for j-homogeneous polynomials (grid large enough to contain the needed rotations)
M = 24; th = np.exp(2j*np.pi*np.arange(M)/M)
def sup2(a):  # q = sum a_ik x_i y_k on T^2 x T^2, gauge x_1 = y_1 = 1 is not allowed for sums -> full grid
    x = np.array(list(itertools.product(th, th)))
    return (x @ a) @ x.T
a1, a2 = [rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)) for _ in range(2)]
q1, q2 = sup2(a1).ravel(), sup2(a2).ravel()
s = max(np.abs(q1[:, None]+q2[None, i:i+400]).max() for i in range(0, len(q2), 4000))
print("(B') ||q1||+||q2|| = %.4f, max |q1+q2| over part of the grid = %.4f (must approach the sum)" % (np.abs(q1).max()+np.abs(q2).max(), s))
k1 = np.argmax(np.abs(q1)); k2 = np.argmax(np.abs(q2)); rot = np.exp(2j*np.pi*np.arange(720)/720)
print("     after rotation of block 2 by zeta:", "%.4f" % np.abs(q1[k1]+rot**2*q2[k2]).max())
