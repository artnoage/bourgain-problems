"""Exact identities behind Prop. 2.3 of RESULT.md, tested on the cyclic group Z_N (all sums finite, no localisation).
alpha: Z_N -> Z_N arbitrary, E subset of Z_N arbitrary, omega supported on E, |omega|<=1.
"""
import numpy as np
rng = np.random.default_rng(5)
N = 24
Z = np.arange(N)
cg = lambda: rng.normal(size=N)+1j*rng.normal(size=N)
E = rng.random(N) < .6
al = rng.integers(0, N, N)
om = np.where(E, np.exp(2j*np.pi*rng.random(N))*rng.random(N), 0)
F, G, H = cg(), cg(), cg()
ft = lambda f: np.fft.fft(f)            # \hat f(k) = sum f(u) e(-uk/N)
e = lambda t: np.exp(2j*np.pi*t/N)
D = lambda s, f: f*np.conj(np.roll(f, -s))          # D_s f(u) = f(u) conj f(u+s)

inner = np.array([sum(om[y]*F[(x+al[y]) % N]*G[(x+y) % N] for y in Z) for x in Z])
Lam = (inner*H).sum()
assert abs(Lam)**2 <= (abs(H)**2).sum()*(abs(inner)**2).sum()+1e-9
Et = lambda t: [y for y in Z if E[y] and E[(y+t) % N]]
s = lambda y, t: (al[(y+t) % N]-al[y]) % N
Phi = lambda t, y: sum(D(s(y, t), F)[u]*D(t, G)[(u+y-al[y]) % N] for u in Z)
lhs = (abs(inner)**2).sum()
rhs = sum(om[y]*np.conj(om[(y+t) % N])*Phi(t, y) for t in Z for y in Et(t))
print("Step 1, |inner|^2 identity:", abs(lhs-rhs))
t = 5; y = Et(t)[1]
K = lambda r, ss, u: D(ss, F)[u % N]*np.conj(D(ss, F)[(u+r) % N])
Gam = lambda r, tt, v: D(tt, G)[v % N]*np.conj(D(tt, G)[(v+r) % N])
print("Step 1, |Phi_t(y)|^2 identity:", abs(abs(Phi(t, y))**2-sum(K(r, s(y, t), v-y+al[y])*Gam(r, t, v) for r in Z for v in Z)))
# Fourier transform of K_{r,s}
r, ss = 7, 3
fs = ft(D(ss, F)); Kh = ft(np.array([K(r, ss, u) for u in Z]))
Kh2 = np.array([sum(fs[k]*np.conj(fs[(k-z) % N])*e(-(k-z)*r) for k in Z)/N for z in Z])
print("Step 2, hat K_{r,s} formula:", abs(Kh-Kh2).max())
# Step 3
sig = 4
print("Step 3, D_s F conj D_s F(.+sigma) = D_sigma F conj D_sigma F(.+s):",
      abs(D(ss, F)*np.conj(np.roll(D(ss, F), -sig))-D(sig, F)*np.conj(np.roll(D(sig, F), -ss))).max())
a1 = (D(sig, F)*np.conj(np.roll(D(sig, F), -ss))).sum()
a2 = sum(abs(ft(D(sig, F))[z])**2*e(-z*ss) for z in Z)/N
print("Step 3, correlation = FT of |hat D_sigma F|^2:", abs(a1-a2))
z = 9; q = E*e(z*al)
b1 = sum(e(-z*s(y, t)) for y in Et(t)); b2 = sum(abs(ft(q)[k])**2*e(-k*t) for k in Z)/N
print("Step 3, int_{E_t} e(-zeta s(y,t)) dy = FT of |hat q|^2:", abs(b1-b2))
Nz = sum(abs(sum(e(-z*s(y, tt)) for y in Et(tt))) for tt in Z)
bound = np.sqrt(N)*np.sqrt((abs(ft(q))**4).sum()/N)
print("Step 3, N(zeta) <= C(int |hat q|^4)^(1/2):", Nz, "<=", bound, "<=", np.sqrt(N)*abs(ft(q)).max()*np.sqrt((abs(q)**2).sum()))
# Step 4
Fh = ft(F)
c1 = ft(D(sig, F))[z]; c2 = sum(Fh[k]*np.conj(Fh[(k-z) % N])*e(-(k-z)*sig) for k in Z)/N
print("Step 4, hat D_sigma F(zeta) formula:", abs(c1-c2))

# full chain with a Fejer window on Z_N: for every t, J(t)
l = 5
fej = np.zeros(N)
for m in range(-l, l+1): fej[m % N] += (1-abs(m)/l)/l
Psi = lambda kJ: np.array([sum(fej[m]*e(-(k-kJ)*m) for m in Z).real for k in Z])
tot1 = 0; tot2 = 0
for tt in Z:
    kJ = rng.integers(N); P = Psi(kJ)
    tot1 += sum((P*abs(ft(D(s(y, tt), F)))**2).sum()/N for y in Et(tt))
tot2 = sum(fej[m]*sum(abs(ft(D(m, F))[z])**2/N*sum(abs(sum(e(-z*s(y, tt)) for y in Et(tt))) for tt in Z) for z in Z) for m in Z)
print("Step 3, (2.11) chain: %.4f <= %.4f" % (tot1, tot2))
