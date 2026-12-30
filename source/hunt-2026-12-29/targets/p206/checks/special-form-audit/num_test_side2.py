#!/usr/bin/env python3
"""Second set of side checks for Remark 3 of SPECIAL-FORM.md (float64, no claim of proof).

G) q EVEN, k = 2h ODD about y = 0, one symmetric kink b odd, b: -pi/2 -> pi/2, q = cos b, k = sin b
   on the whole kink, plateau k = +-1 at its ends, elsewhere qk = 0.  Four sheets of the type (S.1), cut at the
   centre of the kink (all sheets have the value i there), psi-path on the interval I around y = 1/2.
   Expected: |f| = 1, uhat = 0 on 2+4Z, vhat = 0 on odd n, f(-x) = -conj f(x), wind f = -2.
   So -i f = e^{i theta} with theta odd.
H) Random test of the two identities behind the parity lemma:
   pattern (uhat = 0 on 2+4Z, vhat = 0 on odd n) and u even, v odd   =>  v(0)=v(1/4)=v(1/2)=0, u(0)+u(1/2)=2u(1/4);
   pattern and u odd, v even                                          =>  u(0)=u(1/2)=0, v(0)=v(1/2).
I) hypothesis (4) not needed: sheet increments when T is cut at c_2: 0, 0, 0, -2pi.
"""
import numpy as np

rng = np.random.default_rng(29)
gam = np.array([1, 0, -1, 0.0])
sig = np.array([0, 1, 0, -1.0])
dlt = np.array([1, -1, 1, -1.0])


def UV(q, k):
    """the functions U_l, V_l of the text on the cross qk = 0"""
    q = np.asarray(q); k = np.asarray(k)
    a1 = np.where((k == 0) & (q < 0), 2 * np.sqrt(np.clip(np.abs(q) * (1 - np.abs(q)), 0, None)), 0.0)
    a2 = np.where((k == 0) & (q > 0), 2 * np.sqrt(np.clip(q * (1 - q), 0, None)), 0.0)
    b2 = np.where(q == 0, np.sqrt(np.clip(1 - k * k, 0, None)), 1 - np.abs(q))
    U = k + a1 * gam[:, None] + a2 * sig[:, None]
    V = q + b2 * dlt[:, None]
    return U, V


def rough(n, amp, H=0.35):
    """rough function on n points, zero at both ends, |.| <= amp"""
    t = np.linspace(0, 1, n)
    s = np.zeros(n)
    for j in range(1, 13):
        s += 2.0 ** (-H * j) * np.cos(2 * np.pi * (2 ** j * t + rng.random()))
    s = s - (s[0] + (s[-1] - s[0]) * t)
    m = np.max(np.abs(s))
    return amp * s / m


def incr(f):
    return np.sum(np.angle(f[1:] / f[:-1]))


print("G) q even, k odd, single symmetric kink b: -pi/2 -> pi/2")
N = 2 ** 18                     # points on [0,1/2]
y = np.linspace(0, 0.5, N + 1)  # half circle; the other half by symmetry
q = np.zeros(N + 1); k = np.zeros(N + 1)
# half of the kink on [0,0.08]: b from 0 to pi/2 (rough, may overshoot)
i1 = int(0.16 * N); i2 = int(0.24 * N); i3 = int(0.34 * N); i4 = int(0.6 * N); i5 = int(0.84 * N)
tt = np.linspace(0, 1, i1 + 1)
b = np.pi / 2 * tt + rough(i1 + 1, 0.45)
q[:i1 + 1] = np.cos(b); k[:i1 + 1] = np.sin(b)
q[i1] = 0.0; k[i1] = 1.0
k[i1:i2 + 1] = 1.0
k[i2:i3 + 1] = np.clip(np.linspace(1, 0, i3 - i2 + 1) + rough(i3 - i2 + 1, 0.3), -1, 1)
k[i3] = 0.0
q[i3:i4 + 1] = rough(i4 - i3 + 1, 0.93); q[i3] = q[i4] = 0.0
k[i4:i5 + 1] = rough(i5 - i4 + 1, 0.97); k[i4] = k[i5] = 0.0
# [i5,N]: q = k = 0, half of the interval I around y = 1/2
U = np.zeros((4, N + 1)); V = np.zeros((4, N + 1))
U[:, :i1 + 1] = k[:i1 + 1]; V[:, :i1 + 1] = q[:i1 + 1]
u_, v_ = UV(q[i1:i5 + 1], k[i1:i5 + 1])
U[:, i1:i5 + 1] = u_; V[:, i1:i5 + 1] = v_
psi = np.linspace(0, np.pi / 2, N - i5 + 1)
U[:, i5:] = np.sin(psi) * (gam + sig)[:, None]
V[:, i5:] = np.cos(psi) * dlt[:, None]
# second half: u_l(y) = -u_{-l-1}(1-y), v_l(y) = v_{-l-1}(1-y)
perm = [(-l - 1) % 4 for l in range(4)]
U2 = -U[perm][:, ::-1]; V2 = V[perm][:, ::-1]
print("   jump at y=1/2: %.1e" % max(np.max(np.abs(U2[:, 0] - U[:, -1])), np.max(np.abs(V2[:, 0] - V[:, -1]))))
UU = np.concatenate([U, U2[:, 1:]], axis=1); VV = np.concatenate([V, V2[:, 1:]], axis=1)
print("   gluing (S.2): %.1e" % max(np.max(np.abs(UU[l, -1] - UU[(l + 1) % 4, 0]) + np.abs(VV[l, -1] - VV[(l + 1) % 4, 0])) for l in range(4)))
u = np.concatenate([UU[l, :-1] for l in range(4)]); v = np.concatenate([VV[l, :-1] for l in range(4)])
f = u + 1j * v
F = np.append(f, f[0])
print("   max | |f|-1 | = %.1e,  wind f = %.12f" % (np.max(np.abs(np.abs(f) - 1)), incr(F) / (2 * np.pi)))
fr = np.roll(f[::-1], 1)        # f(-x)
print("   max | f(-x) + conj f(x) | = %.1e" % np.max(np.abs(fr + np.conj(f))))
M = len(f); uh = np.fft.fft(u) / M; vh = np.fft.fft(v) / M
n = np.fft.fftfreq(M, 1 / M).astype(int)
print("   max |uhat| on 2+4Z = %.1e,  max |vhat| on odd n = %.1e" % (np.max(np.abs(uh[n % 4 == 2])), np.max(np.abs(vh[n % 2 == 1]))))
print("   sheet values at y=0:", np.round(UU[:, 0] + 1j * VV[:, 0], 12))
g = -1j * f
print("   -i f: max |Re(-if)(-x) - Re(-if)(x)| = %.1e, max |Im(-if)(-x) + Im(-if)(x)| = %.1e" % (
    np.max(np.abs(np.roll(g.real[::-1], 1) - g.real)), np.max(np.abs(np.roll(g.imag[::-1], 1) + g.imag))))

print("H) identities behind the parity lemma, random trigonometric polynomials with the 4-sheet pattern")
e1 = e2 = 0.0
for _ in range(200):
    K = 40
    m = np.arange(1, K + 1)
    cu = rng.normal(size=K) * (m % 4 != 2); cv = rng.normal(size=K) * (m % 2 == 0)
    cu0, cv0 = rng.normal(size=2)
    c = lambda co, x: np.sum(co * np.cos(2 * np.pi * m * x))
    s = lambda co, x: np.sum(co * np.sin(2 * np.pi * m * x))
    # u even, v odd
    ue = lambda x: cu0 + c(cu, x); vo = lambda x: s(cv, x)
    e1 = max(e1, abs(vo(0)), abs(vo(.25)), abs(vo(.5)), abs(ue(0) + ue(.5) - 2 * ue(.25)))
    # u odd, v even
    uo = lambda x: s(cu, x); ve = lambda x: cv0 + c(cv, x)
    e2 = max(e2, abs(uo(0)), abs(uo(.5)), abs(ve(0) - ve(.5)))
print("   u even, v odd: max error %.1e;   u odd, v even: max error %.1e" % (e1, e2))

print("I) S1 without hypothesis (4): cut at c_2, sheet increments / pi")
N = 2 ** 18
Y = np.linspace(0, 1, N + 1)
q = np.zeros(N + 1); k = np.zeros(N + 1)
j1 = int(.1 * N); j2 = int(.3 * N); j3 = int(.45 * N); j4 = int(.6 * N); j5 = int(.75 * N)
k[:j1 + 1] = 1.0
k[j1:j2 + 1] = np.clip(np.linspace(1, 0, j2 - j1 + 1) + rough(j2 - j1 + 1, .3), -1, 1); k[j2] = 0
q[j2:j3 + 1] = rough(j3 - j2 + 1, .9); q[j2] = q[j3] = 0
k[j3:j4 + 1] = rough(j4 - j3 + 1, .9); k[j3] = k[j4] = 0
bb = np.linspace(-np.pi / 2, 0, j5 - j4 + 1) - np.abs(rough(j5 - j4 + 1, .3)) * np.linspace(0, 1, j5 - j4 + 1)
bb = np.clip(bb, -np.pi / 2, 0)
q[j4:j5 + 1] = np.cos(bb); q[j4] = 0; q[j5] = 1.0
U, V = UV(q, k)
b = np.pi / 2 * np.linspace(0, 1, N - j5 + 1) + np.abs(rough(N - j5 + 1, .4))
b[0] = 0; b[-1] = np.pi / 2
U[:, j5:] = np.sin(b); V[:, j5:] = np.cos(b); U[:, -1] = 1; V[:, -1] = 0
inc = [incr(U[l] + 1j * V[l]) / np.pi for l in range(4)]
print("   ", np.round(inc, 9), " sum/2 = wind = %.9f" % (sum(inc) / 2),
      " end values equal: %.1e" % max(np.max(np.abs(U[:, 0] - 1)), np.max(np.abs(U[:, -1] - 1)), np.max(np.abs(V[:, 0])), np.max(np.abs(V[:, -1]))))
