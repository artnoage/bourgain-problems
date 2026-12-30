"""Moebius maps x -> p + lam O J(x-q) in double precision; loxodromic elements with given fixed points; stereographic projection."""
import numpy as np
I3 = np.eye(3)
def J(v): return v/(v@v)
def R(v): return I3-2*np.outer(v, v)/(v@v)
def V(x): return np.array([*x, x@x, 1.0])
def D(x, h): return np.array([*h, 2*x@h, 0.0])
class Mob:
    __slots__ = ('p', 'lam', 'O', 'q')
    def __init__(s, p, lam, O, q): s.p, s.lam, s.O, s.q = p, lam, O, q
    def __call__(s, x): return s.p+s.lam*(s.O@J(x-s.q))
    def inv(s): return Mob(s.q, s.lam, s.O.T, s.p)
    def __mul__(a, b):
        e = b.p-a.q
        return Mob(a(b.p), a.lam*b.lam/(e@e), a.O@R(e)@b.O, b.inv()(a.q))
def loxo(u, v, kap, rho):
    """attracting fixed point v, repelling u, multiplier kap>1, rotation rho in the chart J(x-v)-J(u-v)"""
    b = J(u-v)
    phi = lambda x: J(x-v)-b
    phii = lambda z: v+J(z+b)
    g = lambda x: phii(kap*rho@phi(x))
    p = v+J(b-kap*rho@b); q = v+J(b-rho.T@b/kap)
    M = np.array([g(q+J(z))-p for z in I3]).T
    lam = abs(np.linalg.det(M))**(1/3); O = M/lam
    # clean orthogonality
    U, _, W = np.linalg.svd(O); return Mob(p, lam, U@W, q)
# stereographic projection from N in S^3 (orthonormal basis B3 of N^perp)
N = np.array([1., .3, 1., .55]); N /= np.linalg.norm(N)
B3 = np.linalg.svd(N[None, :])[2][1:]
def st(x): return B3@x/(1-x@N)
def dst(x, t):   # derivative of st at x applied to the tangent vector t, normalised
    a = 1-x@N; w = B3@t/a+B3@x*(t@N)/a**2; return w/np.linalg.norm(w)
def orth(rng, sign=None):
    q, r = np.linalg.qr(rng.normal(size=(3, 3))); q = q*np.sign(np.diag(r))
    if sign is not None and np.linalg.det(q)*sign < 0: q = -q
    return q
def rot_about(rng, axis, refl):
    """random element of O(3) with rho axis = +-axis; refl allows orientation reversal"""
    a = axis/np.linalg.norm(axis); B = np.linalg.svd(a[None, :])[2][1:]
    th = rng.uniform(0, 2*np.pi); c, s = np.cos(th), np.sin(th)
    M2 = np.array([[c, -s], [s, c]])
    if refl and rng.random() < .5: M2 = M2@np.diag([1, -1.])
    sg = rng.choice([-1, 1]) if refl else 1
    return sg*np.outer(a, a)+B.T@M2@B
