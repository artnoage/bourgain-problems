#!/usr/bin/env python3
"""Numerical test of Proposition 2.1 (all steps) for B = A(D) on K = T with an extremal function F that has
|F| = 1 only on the lower half circle J and |F| < 1 on the upper half circle.

F : D -> G = { |z|<1, Re z < cos(th1) } conformal (disc cut by a chord), J -> long arc of T, upper half circle -> chord.
lambda = conj(F) omega m, omega >= 0 smooth, supported in J, int omega = 1, int conj(F) omega = 0.
conj(F) omega = conj(h) + nu,  h, nu in H^1_0;  mu = h m; tau = (h + F^2 nu) m.
"""
import numpy as np
from numpy.fft import fft, ifft

N = 2**20
t = 2*np.pi*(np.arange(N)+0.5)/N          # shifted grid, avoids z = +-1
z = np.exp(1j*t)
th1 = np.pi/5
p = np.exp(1j*th1)
al = (np.pi-th1)/np.pi


def F_of(z):
    x = 1j*(1+z)/(1-z)                    # to upper half plane
    # principal branch on the closed upper half plane
    r = np.abs(x); a = np.angle(x)
    a = np.where(a < -1e-9, a+2*np.pi, a)  # boundary round off: negative reals have angle pi
    a = np.clip(a, 0, np.pi)
    xi = np.exp(1j*th1)*r**al*np.exp(1j*al*a)
    return (p-np.conj(p)*xi)/(1-xi)


F = F_of(z)
J = t > np.pi
print("max |F| on T", np.abs(F).max(), " | |F|-1 | on J max", np.abs(np.abs(F[J])-1).max(), " |F| on upper: min/max",
      np.abs(F[~J]).min(), np.abs(F[~J]).max())
# analyticity check of F: negative Fourier coefficients


def coeffs(g):
    c = fft(g)/N
    k = np.fft.fftfreq(N, 1/N).round().astype(int)
    # shift of grid: t_j = 2 pi (j+1/2)/N
    return k, c*np.exp(-1j*np.pi*k/N)


def synth(k, c):
    return ifft(c*np.exp(1j*np.pi*k/N))*N


k_, cF = coeffs(F)
print("negative Fourier coeffs of F, max:", np.abs(cF[k_ < 0]).max())

# omega: bumps in J located where F has given argument
argF = np.angle(F)                         # in (-pi,pi]
def bump(c, w):
    s = (t-c)/w
    out = np.zeros(N)
    ins = np.abs(s) < 1
    out[ins] = np.exp(1-1/(1-s[ins]**2))
    return out

# find t in J with arg F = phi
def t_of(phi):
    d = np.abs(np.exp(1j*argF)-np.exp(1j*phi)); d[~J] = 9
    return t[np.argmin(d)]

phis = [1.05, -1.0, np.pi-0.3, np.pi+0.45]
bs = [bump(t_of(ph), 0.12+0.02*i) for i, ph in enumerate(phis)]
A = np.array([[b.mean() for b in bs], [(np.conj(F)*b).mean().real for b in bs], [(np.conj(F)*b).mean().imag for b in bs]])
from scipy.optimize import linprog
res = linprog(c=[0.3, 0.1, 0.2, 0.4], A_eq=A, b_eq=[1, 0, 0], bounds=[(0.05, None)]*4)
print("LP status", res.message, res.x)
omega = sum(x*b for x, b in zip(res.x, bs))
print("int omega", omega.mean(), "int conj F omega", (np.conj(F)*omega).mean(), "support in J:", np.all(omega[~J] == 0))

k_, c = coeffs(np.conj(F)*omega)
nu = synth(k_, np.where(k_ > 0, c, 0))
hbar = synth(k_, np.where(k_ < 0, c, 0))
h = np.conj(hbar)
print("decomposition error", np.abs(np.conj(F)*omega-hbar-nu).max())
tau = h+F**2*nu
print("extremality: int F dconj(mu) =", (F*hbar).mean(), "  ||lambda|| =", np.abs(np.conj(F)*omega).mean())
# random test that the functional has norm <= 1 on A(D): Blaschke products
rng = np.random.default_rng(1)
best = 0
for _ in range(2000):
    n = rng.integers(1, 6)
    zz = np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    sub = slice(None, None, 256)
    g = np.ones(N//256, complex)
    for a in zz:
        g *= (z[sub]-a)/(1-np.conj(a)*z[sub])
    best = max(best, abs((g*hbar[sub]).mean()))
print("max over 2000 random Blaschke products of |int g dconj(mu)| (must be <= 1):", best)

# (2.1)
for jj in range(4):
    for g in (np.ones(N), z**2, 1/(1-0.5*z)):
        val = (g*F**jj*tau).mean()
        assert abs(val) < 1e-9, val
print("(2.1) verified for j=0..3 and three g")
E = J
lhs = (np.conj(F)*tau)[E].sum()/N
z0 = (np.conj(F)*h)[E].sum()/N
print("Step 2: int_E conj F dtau =", lhs, "   1+2i Im int_E conj F dmu =", 1+2j*z0.imag)
print("mass of |tau| on E:", np.abs(tau[E]).sum()/N, " off E:", np.abs(tau[~E]).sum()/N)

# density s of sigma|_T at u0 = F(e^{i t0}): s = tau/|dargF/dt|
dF = np.gradient(np.unwrap(np.angle(F[J])), t[J])
tJ = t[J]
def s_at(t0):
    i = np.argmin(np.abs(tJ-t0))
    return F[J][i], tau[J][i]/abs(dF[i])

V = lambda l, k: 1.0 if abs(l) <= k else 2-abs(l)/k
for t0 in (1.5*np.pi, t_of(2.0), t_of(-1.8)):
    u0, s0 = s_at(t0)
    print("\nu0 =", np.round(u0, 5), " s(u0) =", np.round(s0, 6), "|s| = t(u0) =", abs(s0))
    for k in (2, 4):
        for r in (0.9, 0.99, 0.999, 0.9998):
            w = r*u0
            eta = (F-w)/(1-np.conj(w)*F)
            kap = (1-abs(w)**2)/(1-np.conj(w)*F)**2
            base = F*kap*tau
            M = np.zeros((2*k+1, k+1), complex)
            for l in range(2*k+1):
                for j in range(k+1):
                    M[l, j] = V(l, k)*(eta**j*np.conj(eta)**(l+1)*base).mean()
            target = np.zeros_like(M)
            for j in range(k+1):
                target[j, j] = s0
            err = np.abs(M-target).sum(axis=0).sum()        # bound for ||ba - c1 iota_k||
            # norm bound of b via the kernel \mathcal V
            nb = 0
            for u in np.exp(2j*np.pi*np.arange(24)/24):
                VV = sum(V(l, k)*u**l*np.conj(eta)**(l+1) for l in range(0, 2*k+1)) + \
                     sum(V(l, k)*u**l*eta**(-l-1) for l in range(-2*k, 0))
                nb = max(nb, (np.abs(VV)*np.abs(base)).mean())
            zeros = max(abs((eta**i*base).mean()) for i in range(0, 2*k))
            print(f" k={k} r={r}: ||ba-c1 id|| <= {err:.3e}  norm bound of b {nb:.4f}  (4t(u0) = {4*abs(s0):.4f}, 3t = {3*abs(s0):.4f})  zeros {zeros:.1e}"
                  f"  int_D Q_w dsigma_+ = {(np.abs(kap*tau)[~J]).sum()/N:.2e}")
