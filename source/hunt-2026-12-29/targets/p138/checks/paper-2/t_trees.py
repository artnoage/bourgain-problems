# Random trees for Lemmas 3.3, 3.4 (and (3.2)).  Exact integers.
import random, math, sys
from collections import Counter
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
br = lambda n: max(1, abs(n))
def kvec(lam):
    k = Counter()
    for n, s in lam: k[n] -= s            # k_n = #(n,-) - #(n,+)
    return {n: c for n, c in k.items() if c}
def w1(k): return max(br(n) for n in k)
def w4(lam): return sorted((br(n) for n, s in lam), reverse=True)[3]
def simple_pairs(lam):
    c = Counter(lam)
    return sorted([n for n in set(n for n, s in lam) if c[(n, 1)] == 1 and c[(n, -1)] == 1], key=lambda n: -br(n))
def V(lam, l):
    sp = simple_pairs(lam)
    if not sp: return 1.0
    ex = set(sp[:l]); v = max([1]+[br(n) for n, s in lam if n not in ex])
    return max(1.0, br(sp[0])/v)
def W(lam):
    k = kvec(lam)
    if not k: return 1.0
    return max(1.0, math.sqrt(w1(k))/(8*len(lam)*w4(lam)))
def D(lam): return -sum(s*n*n for n, s in lam)
def good(lam):
    k = kvec(lam); return bool(k) and 8*abs(D(lam)) >= w1(k)
def bad(lam):
    k = kvec(lam); return bool(k) and len(lam) == 4 and all(2*br(n) >= w1(k) for n, s in lam)

def pool():
    I = 10**random.choice([13, 14, 16]); J = 10**random.choice([6, 7, 8, 12, 13]); 
    base = [I, I+1, -I, I-1, J, J+1, -J, J-1, I+J, I-J] + [0, 1, -1, 2, -2, 3]*2
    return base
def rnd_vertex(P, first=None, sizes=(4, 6, 8)):
    """random monomial with (2.2), containing the letter `first`"""
    for _ in range(200):
        r = random.choice(sizes)
        lam = [first] if first else []
        # often insert conjugate pairs / telescoping differences
        while len(lam) < r-1:
            n = random.choice(P); s = random.choice([1, -1])
            if random.random() < 0.5 and len(lam) <= r-3:
                lam += [(n, 1), (n+random.choice([0, 0, 0, 1, -1]), -1)]
            else: lam.append((n, s))
        lam = lam[:r-1]
        ch = sum(s for n, s in lam); mo = sum(s*n for n, s in lam)
        if abs(ch) != 1: continue
        lam.append((mo*(-1)*(-ch), -ch))
        assert sum(s for n, s in lam) == 0 and sum(s*n for n, s in lam) == 0
        return lam
    return None

def rnd_tree():
    P = pool()
    root = rnd_vertex(P)
    if root is None: return None
    verts = [list(root)]; leaves = [(0, x) for x in range(len(root))]; edges = []
    for _ in range(random.choice([1, 2, 2, 3, 3, 4])):
        v, x = random.choice(leaves)
        n, s = verts[v][x]
        for _ in range(60):
            lam = rnd_vertex(P, (n, -s))
            if lam and (good(lam) or bad(lam)): break
        else: return None
        w = len(verts); verts.append(lam); leaves.remove((v, x)); leaves += [(w, y) for y in range(1, len(lam))]
        edges.append(((v, x), (w, 0)))
    return verts, leaves, edges

stat = Counter(); T = int(sys.argv[2]) if len(sys.argv) > 2 else 400000
for t in range(T):
    tr = rnd_tree()
    if tr is None: continue
    verts, leaves, edges = tr
    lam = [verts[v][x] for v, x in leaves]; R = sum(len(v) for v in verts); n = len(verts)-1
    assert R == len(lam)+2*n
    stat['trees'] += 1
    assert sum(s for n_, s in lam) == 0 and sum(s*n_ for n_, s in lam) == 0
    if kvec(lam):
        assert W(lam) <= R*R*max(W(v) for v in verts)*(1+1e-12), (verts, leaves)
    sp = simple_pairs(lam)
    if not sp: continue
    stat['with simple pair'] += 1
    i = br(sp[0]); j = br(sp[1]) if len(sp) > 1 else None
    F = [v for v in verts[1:] if good(v)]
    # (a)
    A1 = V(lam, 1) <= 2*R*R*max(V(v, 1) for v in verts)
    A2 = any(w1(kvec(v)) >= i for v in F)
    assert A1 or A2, ('a', verts, leaves, edges)
    if not A1: stat['(a) second alternative needed'] += 1
    B1 = V(lam, 2) <= 8*R**4*max(V(v, 2) for v in verts)
    B2 = any(2*w1(kvec(v)) >= i for v in F)
    B3 = j is not None and i <= 2*j*max(V(v, 1) for v in verts) and any(2*w1(kvec(v)) >= j for v in F)
    assert B1 or B2 or B3, ('b', verts, leaves, edges)
    if not B1: stat['(b) first alternative false'] += 1
    if not B1 and not B2: stat['(b) only third alternative'] += 1
print(dict(stat))
