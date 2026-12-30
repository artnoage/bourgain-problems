# Check of the second derivation of Lemma 3.3 (Green's formula), exact identities, 256-bit complex balls (python-flint).
# S(V) := { g on (Lambda\V) u Z : (Dg)_b = 0 for all b in Lambda\V },  F^V_g(z) := sum_{b in Lambda\V, b~z} g_b  (z in Z).
#  (i)   sum_Z ( g F^V_psi - psi F^V_g ) = 0                         for g, psi in S(V)
#  (ii)  F^V_g = -(Theta g_Z)
#  (iii) S(V') -> S(V) by restriction, V' = V minus the front of one corner
#  (iv)  for w: g_w in S(V) with values on Z: Green = - sum_i w_i (psi(x_i)+psi(x_{i+1})) + remainder of the size of the defects
import random, sys
from flint import acb, acb_mat, arb, ctx
from geom import Shape, nb, CORN
ctx.prec = 256
rnd = random.Random(5)
L, K = 8, 3
c = (1, 1)
V = Shape(L, {cc: K for cc in CORN}); Vp = V.cut(c)
R = [x for x in V.V if x not in Vp.Vs]
assert set(R) == set(V.front[c])
# exterior: ring of sites up to |x| <= L+2 plus random extra bonds, random real potentials, some ports; 3 more sites linked at random
S0 = set(V.V)
ring = [(a, b) for a in range(-L-2, L+3) for b in range(-L-2, L+3) if (a, b) not in S0]
extra = [('e', i) for i in range(3)]
ext = ring+extra
def neigh(b):
    out = [y for y in nb(b) if (y in S0 or y in ringset)] if b[0] != 'e' else []
    return out+links.get(b, [])
ringset = set(ring); links = {}
def link(a, b): links.setdefault(a, []).append(b); links.setdefault(b, []).append(a)
far = [x for x in ring if max(abs(x[0]), abs(x[1])) == L+2]
for e in extra:
    for x in rnd.sample(far, 4): link(e, x)
for _ in range(10):
    a, b = rnd.sample(far, 2)
    if b not in neigh(a): link(a, b)
def num(lo, hi): return acb(arb(rnd.randint(int(lo*2**40), int(hi*2**40)))/2**40)
pot = {x: num(-6, 6) for x in ext}
E = num(-3, 3)
port = {x: num(0.1, 2) if rnd.random() < 0.3 else acb(0) for x in ext}
vR = {x: E+num(-5, 5) for x in R}
def solve_ext(shape, front_vals):
    # g on Lambda\shape with (Dg)=0 there and prescribed boundary values on shape.Z
    W = ext+[x for x in V.V if x not in shape.Vs]
    ix = {x: i for i, x in enumerate(W)}; n = len(W)
    M = acb_mat(n, n); rhs = acb_mat(n, 1)
    for x in W:
        i = ix[x]
        d = (pot[x]-E-acb(0, 1)*port[x]) if x in pot else (vR[x]-E)
        M[i, i] = d
        for y in neigh(x) if x not in S0 else nb(x):
            if y in ix: M[i, ix[y]] += 1
            else:
                rhs[i, 0] -= front_vals[y]
    s = M.solve(rhs)
    g = {x: s[ix[x], 0] for x in W}; g.update(front_vals)
    return g
def flux(shape, g):
    return {z: sum((g[b] for b in (nb(z)) if b not in shape.Vs), acb(0)) for z in shape.Z}
def rnd_vals(shape): return {z: acb(arb(rnd.randint(-2**40, 2**40))/2**40, arb(rnd.randint(-2**40, 2**40))/2**40) for z in shape.Z}
def m(x): return float(abs(x).upper())
worst = [0, 0, 0]
for rep in range(3):
    g = solve_ext(V, rnd_vals(V)); psi1 = solve_ext(V, rnd_vals(V))
    psi = solve_ext(Vp, rnd_vals(Vp))                     # in S(V')
    # (iii): the restriction of psi is in S(V): it is determined by its values on Z
    psi_r = solve_ext(V, {z: psi[z] for z in V.Z})
    worst[2] = max(worst[2], max(m(psi_r[x]-psi[x]) for x in ext))
    for q in (psi1, psi_r):
        Fg, Fq = flux(V, g), flux(V, q)
        worst[0] = max(worst[0], m(sum((g[z]*Fq[z]-q[z]*Fg[z] for z in V.Z), acb(0))))
    # (iv) Green with a function whose flux is prescribed: exact form
    w = [num(-1, 1) for _ in range(K)]
    qw = {z: acb(0) for z in V.Z}
    x = V.front[c]
    for i in range(K): qw[x[i]] += w[i]; qw[x[i+1]] += w[i]
    Fg = flux(V, g); F = flux(V, psi_r)
    lhs = sum((w[i]*(psi[x[i]]+psi[x[i+1]]) for i in range(K)), acb(0))
    rhs = sum((g[z]*F[z]-psi[z]*(Fg[z]-qw[z]) for z in V.Z), acb(0))
    worst[1] = max(worst[1], m(lhs-rhs))
    # inner neighbours a_i of the front: the flux of psi in V' is psi(x_i)+psi(x_{i+1})
    Fp = flux(Vp, psi)
    a = V.a[c]
    worst[1] = max(worst[1], max(m(Fp[a[i]]-psi[x[i]]-psi[x[i+1]]) for i in range(K)))
print('Green (i) %.1e   (iv) and flux at a_i %.1e   restriction (iii) %.1e' % tuple(worst))
