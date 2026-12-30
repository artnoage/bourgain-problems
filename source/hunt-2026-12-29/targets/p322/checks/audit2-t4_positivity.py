"""Lemma 4.1 (recursion, invariant subspaces) symbolically; the supplement: for 0<|lam|<1/2, |E|<2+|lam| some word
A_{w'} A_w^{m-1} is elliptic; size of the density of nu_E at energies with |E|+|lam|>2."""
import numpy as np
import sympy as sp
from common import *

a, b, c, t, E, v, w = sp.symbols("a b c t E v w", real=True)
d = (1 + b * c) / a
B = sp.Matrix([[a, b], [c, d]])
T = sp.Matrix([[1, t], [0, 1]])
print("B T B^-1 =", sp.simplify(B * T * B.inv()))
A = lambda x: sp.Matrix([[E - x, -1], [1, 0]])
print("A_v A_w^-1 =", sp.simplify(A(v) * A(w).inv()), "  A_v^-1 A_w =", sp.simplify(A(v).inv() * A(w)))
P = sp.Matrix([[0, 1], [1, 0]])
print("P A P - A^-1 =", sp.simplify(P * A(v) * P - A(v).inv()))
ph, m = sp.symbols("phi m", positive=True)
Aw = sp.Matrix([[2 * sp.cos(ph), -1], [1, 0]])
for k in (1, 2, 3, 5):
    M = Aw ** k
    N = sp.Matrix([[sp.sin((k + 1) * ph), -sp.sin(k * ph)], [sp.sin(k * ph), -sp.sin((k - 1) * ph)]]) / sp.sin(ph)
    assert sp.simplify((M - N).applyfunc(lambda z: sp.simplify(sp.expand_trig(z)))) == sp.zeros(2)
print("powers of an elliptic matrix: ok")

rng = np.random.default_rng(3)
worst = 0
for _ in range(200000):
    lam = rng.uniform(0, .5) if rng.random() < .8 else 10 ** rng.uniform(-6, -0.31)
    if rng.random() < .5:
        EE = rng.uniform(0, 2 + lam)
    else:
        EE = 2 + lam - 10 ** rng.uniform(-9, 0)
    if EE < 0:
        continue
    phi_ = np.arccos((EE - lam) / 2)
    psi0 = np.arctan2(lam, np.sin(phi_))
    mm = int(np.floor(2 * psi0 / phi_)) + 1
    ang = mm * phi_
    tr = 2 * np.cos(ang) + 2 * lam * np.sin(ang) / np.sin(phi_)
    assert 2 * psi0 < ang < np.pi, (lam, EE)
    worst = max(worst, abs(tr))
print("supplement: m = floor(2 psi0/phi)+1 always gives an elliptic word; largest |trace| =", worst)
# direct check of the trace with matrix powers
for lam, EE in [(.3, 1.9), (.3, 2.1), (.45, 2.4), (.1, 2.05), (.2, 0.0)]:
    phi_ = np.arccos((EE - lam) / 2); psi0 = np.arctan2(lam, np.sin(phi_)); mm = int(np.floor(2 * psi0 / phi_)) + 1
    Aw_ = np.array([[EE - lam, -1], [1, 0]]); Awp = np.array([[EE + lam, -1], [1, 0]])
    print(f"lam={lam} E={EE}: m={mm}, trace of A_w' A_w^(m-1) = {np.trace(Awp @ np.linalg.matrix_power(Aw_, mm-1)):.5f}")

M = 2 ** 18
for lam, EE in [(.25, .9), (.25, 1.8), (.25, 1.95), (.25, 2.1), (.25, 2.2), (.45, .3), (.1, 2.05)]:
    L = Law(lam, EE, M=M, itmax=60000)
    wd = 2 ** 9
    dens = (L.h[wd:] - L.h[:-wd]) / (wd * PI / M)
    print(f"lam={lam} E={EE}: smallest mean density over arcs of length {wd*PI/M:.1e}: {dens.min():.3e}, largest {dens.max():.3e}, iterations {L.iters}, err {L.err:.1e}")
