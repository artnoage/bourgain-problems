# Independent derivation of the quadratic part of J_2 in the actions (Lemma 44.4) by the Birkhoff normal form,
# as in the "check of the quadratic term" in 36.3.  Exact rational arithmetic in units of 2*pi.
#
# u = sum c_k e^{2 pi i k x}.  {F,G} = sum_j 2 pi i j F_{c_j} G_{c_-j}.
# H = H2+H3,  H2 = 1/2 sum (2 pi k)^2 |c_k|^2, H3 = sum c_k c_l c_n (k+l+n=0)
# chi = sum c_k c_l c_n/(3 i (2 pi)^3 k l n),  {chi,H2} = H3 .
# J2 = J22+J23+J24, J22 = 1/2 sum (2 pi k)^4 |c_k|^2, J23 = 5 int u u_x^2, J24 = 5/2 int u^4.
# The same transformation removes the cubic part of J2, so {chi,J22} = J23 must hold, and the quartic part of
# the normal form is the average of J24 + 1/2 {J23,chi} over all angles.
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict

def add(P, key, val):
    key = tuple(sorted(key)); P[key] += val
    if P[key] == 0: del P[key]

def cubic(modes, coef):
    P = defaultdict(Fr)
    for k, l in product(modes, repeat=2):
        n = -k-l
        if n in modes: add(P, (k, l, n), coef(k, l, n))
    return P

def bracket(P, Q, scale=1):
    # returns sum_j j * dP/dc_j * dQ/dc_{-j}   (factor 2 pi i left out)
    out = defaultdict(Fr)
    dP = defaultdict(lambda: defaultdict(Fr)); dQ = defaultdict(lambda: defaultdict(Fr))
    for (S, d) in ((P, dP), (Q, dQ)):
        for key, v in S.items():
            for j in set(key):
                r = list(key); m = r.count(j); r.remove(j); d[j][tuple(r)] += v*m
    for j in list(dP):
        if -j in dQ:
            for a, x in dP[j].items():
                for b, y in dQ[-j].items(): add(out, a+b, x*y*j*scale)
    return out

def angle_average(P):
    out = {}
    for key, v in P.items():
        if all(key.count(k) == key.count(-k) for k in set(key)): out[key] = v
    return out

def run(E, cut):
    """u supported on the modes +-E; the intermediate mode j in {J23,chi} runs over all |j|<=cut."""
    modes = [k for k in range(-cut, cut+1) if k != 0]
    # J23 = 5 int u u_x^2 = 5 sum c_k c_l c_n (2 pi i l)(2 pi i n) = -5 (2pi)^2 sum l n c c c ; symmetrize: -5/3 (kl+ln+nk)
    J23 = cubic(modes, lambda k, l, n: Fr(-5, 3)*(k*l+l*n+n*k))         # in units (2pi)^2
    chi = cubic(modes, lambda k, l, n: Fr(1, 3*k*l*n))                  # in units 1/(i (2pi)^3)
    # check {chi,J22} = J23 :  2 pi i j d_j chi * (2pi)^4 j^4 c_j  -> factor (2 pi i)(2pi)^4/(i (2pi)^3) = (2pi)^2
    chk = defaultdict(Fr)
    for key, v in chi.items():
        s = sum(k**5 for k in key)
        # d/dt of c_k under {.,J22}: {c_k,J22} = 2 pi i k (2pi)^4 k^4 c_k
        add(chk, key, v*s)
    assert dict(chk) == dict(J23), "cubic part does not cancel"
    # 1/2 {J23,chi} = 1/2 (2 pi i)(2pi)^2/(i(2pi)^3) sum = 1/2 sum_j j dJ23/dc_j dchi/dc_-j  : units (2pi)^0
    Q = bracket(J23, chi, Fr(1, 2))
    allowed = set(E) | {-e for e in E}
    Q = {k: v for k, v in Q.items() if set(k) <= allowed}
    Q = angle_average(Q)
    # J24 = 5/2 int u^4
    J24 = defaultdict(Fr)
    al = sorted(allowed)
    for a, b, c in product(al, repeat=3):
        d = -a-b-c
        if d in allowed: add(J24, (a, b, c, d), Fr(5, 2))
    J24 = angle_average(J24)
    tot = defaultdict(Fr)
    for S in (Q, J24):
        for k, v in S.items(): tot[k] += v
    # |c_k|^2 = 2 pi k I_k  ->  monomial |c_k|^2|c_l|^2 = (2pi)^2 k l I_k I_l
    res = {}
    for key, v in tot.items():
        pos = tuple(sorted(k for k in key if k > 0))
        res[pos] = res.get(pos, 0)+v*pos[0]*pos[1]      # coefficient in units (2 pi)^2
    # claimed: 5/2 (int u^2)^2 - 40 pi^2 sum n^2 I_n^2 , int u^2 = 2 sum 2 pi n I_n
    # 5/2 * 4 (2pi)^2 (sum n I_n)^2 - 10 (2pi)^2 sum n^2 I_n^2
    claim = {}
    for i, a in enumerate(E):
        for b in E[i:]:
            claim[(a, b)] = Fr(10)*a*b*(2 if a != b else 1) - (10*a*a if a == b else 0)
    return res, claim

for E in ([1], [2], [5], [1, 2], [1, 3], [2, 5], [1, 2, 3], [2, 3, 7], [1, 4, 5, 9]):
    res, claim = run(sorted(E), 2*max(E)+2)
    ok = all(res.get(k, 0) == claim[k] for k in claim) and all(k in claim for k in res)
    print(E, "ok" if ok else "MISMATCH", {k: str(v) for k, v in list(res.items())[:6]})
