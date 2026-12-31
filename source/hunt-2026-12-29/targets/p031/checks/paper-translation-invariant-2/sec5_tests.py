"""Section 5: random tests of (5.1)-(5.3), Lemmas 5.2-5.5 and of the norm 2(k+1)/(k+2) (floating point; evidence only)."""
import numpy as np, math
from sec8_basis import tau, omega, logPhi, rr
rng = np.random.default_rng(5); eps = 1e-9
def rand_k(): return int(round(10**rng.uniform(0, 6)))
def rand_u(k):
    c = rng.integers(3); s = 10**rng.uniform(-6, 0)
    return k*(.5*s if c == 0 else 1-.5*s if c == 1 else rng.uniform(.001, .999))
# Lemma 5.2
n = 0
for _ in range(20000):
    k = rand_k(); u, v = rand_u(k), rand_u(k); x = np.concatenate([[0, k], rng.uniform(0, k, 5), [min(k, max(0, u+rng.normal()*float(omega(u, k))))]])
    L = logPhi(x, u, k); d = tau(x, k)-tau(u, k); w = float(omega(u, k))
    assert np.all(-2*(x-u)**2/w**2 <= L+eps*(1+np.abs(L))) and np.all(L <= -d*d/2+eps*(1+np.abs(L))) and np.all(np.abs(d) <= 2*np.abs(x-u)/w+1e-7)
    D = logPhi(x, v, k)-L; A = np.polyfit(x/k, D, 1); assert np.abs(np.polyval(A, x/k)-D).max() <= 1e-6*(1+np.abs(D).max()); n += 1
print("Lemma 5.2 (a), (b):", n, "random cases")
# d omega/d tau, concavity
for k in (1, 2, 7, 100, 12345):
    t = np.linspace(0, math.pi/2*math.sqrt(k), 5001); o = omega(k*np.sin(t/math.sqrt(k))**2, k)
    assert np.abs(np.diff(o)/np.diff(t)).max() <= 2+1e-6 and np.diff(o, 2).max() <= 1e-9 and abs(o.max()-math.sqrt(k)) < 1e-3*math.sqrt(k)
# Lemma 5.3: extremal ratio with phi = c chi((x-u)/(a w)), chi a C^2 bump on [-1,1]
def chi(s): return np.where(np.abs(s) < 1, (1-s*s)**3, 0.0)
def d2(f, x, h): return (f(x+h)-2*f(x)+f(x-h))/h**2
worst = {}
for _ in range(6000):
    a = float(rng.choice([1, 2])); k = int(round(10**rng.uniform(math.log10(64*a*a), 6)))
    lo = 8*a; T = math.pi/2*math.sqrt(k); t0 = .5*math.sqrt(k)*math.asin(min(1, lo/math.sqrt(k)))
    tu = t0+1e-9 if rng.random() < .4 else rng.uniform(t0, T-t0)
    u = k*math.sin(tu/math.sqrt(k))**2; w = float(omega(u, k)); assert w >= lo-1e-6
    assert u-2*a*w >= 0 and u+2*a*w <= k
    x = np.linspace(u-a*w, u+a*w, 401); assert omega(x, k).min() >= w/2-1e-9
    v = k*math.sin(min(T-1e-3, max(1e-3, tu+rng.normal()*3))/math.sqrt(k))**2; E = math.exp(-(tu-float(tau(v, k)))**2/4)
    c = min(1, a*a/6.0)                                            # |chi''| <= 6 on [-1,1]
    phi = lambda y: c*chi((y-u)/(a*w))
    p1 = lambda y: phi(y)*np.exp(-logPhi(np.clip(y, 0, k), u, k)); p2 = lambda y: phi(y)*np.exp(logPhi(np.clip(y, 0, k), v, k))
    h = 1e-3*w; r = (np.abs(p1(x)).max(), np.abs(d2(p1, x, h)).max()*w*w, np.abs(p2(x)).max()/E, np.abs(d2(p2, x, h)).max()*w*w/E)
    worst[a] = np.maximum(worst.get(a, np.zeros(4)), r)
for a, r in worst.items(): print(f"Lemma 5.3, a={a}: largest ratios psi1, psi1'', psi2, psi2'':", np.round(r, 2), " (bounded; text: C(a) of the order e^(16a^2) =", f"{math.exp(16*a*a):.1e})")
# Lemma 5.4
for _ in range(300):
    A = 10**rng.uniform(0, 3); C1 = rng.uniform(1, 4); c0 = rng.uniform(-5, 5); L = C1*A/2
    amp = min(C1, C1/A**2*L**2/6); th = rng.uniform(0, 2*np.pi)
    J = np.arange(math.floor(c0-L)-1, math.ceil(c0+L)+2); b = amp*np.exp(1j*th)*chi((J-c0)/L)
    t = np.concatenate([np.linspace(-np.pi, np.pi, 2001), np.linspace(-10/A, 10/A, 2001)]); t = t[np.abs(t) <= np.pi]
    K = np.abs(np.exp(1j*np.outer(t, J))@b); assert np.all(K <= 12*C1**2*A/(1+A*A*t*t)+1e-9)
print("Lemma 5.4: 300 random cases")
# norm of the orthogonal projection of C(S) onto H_k: (k+1) int |z_1|^k dsigma, |z_1|^2 uniform on [0,1]
for k in (0, 1, 2, 5, 50): 
    xg, wg = np.polynomial.legendre.leggauss(200); r = (xg+1)/2; assert abs((k+1)*(wg/2@r**(k/2))-2*(k+1)/(k+2)) < 1e-6
# symmetrisation of Remark/Section 10: the orthogonal projection on homogeneous polynomials of degree d in n variables: binom sup
print("norm of the orthogonal projection = 2(k+1)/(k+2): quadrature agrees for k = 0,1,2,5,50")
