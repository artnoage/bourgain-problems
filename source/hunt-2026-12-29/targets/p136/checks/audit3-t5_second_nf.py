"""
Independent numerical check of the mechanism of Section 6 (second normal form, coefficients rational in J).

Averaged Hamiltonian  K = lam*eps^2*(L^2 - |J|^2/2) + eps^4 * Z3,   Z3 = all non trivial resonant sextuples, |n| <= 3,
random coefficients.  Data without exact resonance (W = {0}, i.e. K-set = {0}).
chi = sum  P_{n,m} / (i lam eps^2 k.J) v^(n,m),  P = eps^4 Z3.
w = Phi_chi^{-1}(y).  Section 6 predicts:  sup |J(y(t))-J(y(0))| = O(eps^2)   (oscillation removed by chi)
                                           sup |J(w(t))-J(w(0))| = O(eps^4)   (next order: eps^4/ (eps^2)*eps^2 )
This is a sanity check of signs and of the gain per step, not a proof.
"""
import numpy as np, itertools
rng = np.random.default_rng(5)
G = 3
D = 2*G+1
lam = 1.0
res = []
rg = range(-G, G+1)
for a in itertools.combinations_with_replacement(rg, 3):
    for b in itertools.combinations_with_replacement(rg, 3):
        if a < b and sum(a) == sum(b) and sum(x*x for x in a) == sum(x*x for x in b):
            res.append((a, b, (0.3+0.7*rng.random())*np.exp(2j*np.pi*rng.random())))
print("number of non trivial resonances:", len(res), [r[:2] for r in res])

def kvec(a, b):
    k = np.zeros(D)
    for x in a: k[x+G] += 1
    for x in b: k[x+G] -= 1
    return k
K = [kvec(a, b) for a, b, c in res]

def mono(v, a, b):
    p = 1.0+0j
    for x in a: p *= v[x+G]
    for x in b: p *= np.conj(v[x+G])
    return p

def grad_mono(v, a, b):
    """ d/dvbar of v^(a,b) """
    g = np.zeros(D, complex)
    p = 1.0+0j
    for x in a: p *= v[x+G]
    for i in range(3):
        q = p
        for j in range(3):
            if j != i: q *= np.conj(v[b[j]+G])
        g[b[i]+G] += q
    return g

def XZ(v, eps):
    """ -i d/dvbar of  eps^2*lam*(L^2-|J|^2/2) + eps^4 Z3 ; L part is a common phase: dropped """
    J = np.abs(v)**2
    g = -lam*eps**2*J*v
    for a, b, c in res:
        g = g + eps**4*(c*grad_mono(v, a, b) + np.conj(c)*grad_mono(v, b, a))
    return -1j*g

def Xchi(v, eps):
    J = np.abs(v)**2
    g = np.zeros(D, complex)
    for (a, b, c), k in zip(res, K):
        den = 1j*lam*eps**2*(k@J)
        f = eps**4*c/den            # coefficient at (a,b)
        fb = eps**4*np.conj(c)/(-den)  # coefficient at (b,a): k -> -k
        m = mono(v, a, b)
        g += f*grad_mono(v, a, b) + fb*grad_mono(v, b, a)
        # derivative of coefficients w.r.t. J_l times v_l
        df = -f/(k@J)*k
        dfb = -fb/(k@J)*k
        g += v*(df*m + dfb*np.conj(m))
    return -1j*g

def rk4(f, v, h, eps):
    k1 = f(v, eps); k2 = f(v+0.5*h*k1, eps); k3 = f(v+0.5*h*k2, eps); k4 = f(v+h*k3, eps)
    return v+h/6*(k1+2*k2+2*k3+k4)

def flow_chi(v, s, eps, n=8):
    for _ in range(n): v = rk4(Xchi, v, s/n, eps)
    return v

while True:
    J0 = 0.1+0.9*rng.random(D)
    if min(abs(float(k@J0)) for k in K) > 0.6: break
print("k.J0:", [round(float(k@J0), 3) for k in K])
ph = np.exp(2j*np.pi*rng.random(D))
out = []
for eps in [0.2, 0.14, 0.1, 0.07, 0.05]:
    y = np.sqrt(J0)*ph
    T = 300.0/eps**2       # many periods of the angles
    h = 0.05/eps**2
    N = int(T/h)
    Jy0 = np.abs(y)**2; Jw0 = np.abs(flow_chi(y, -1.0, eps))**2
    my = mw = 0
    for i in range(N):
        y = rk4(XZ, y, h, eps)
        if i % 5 == 0:
            my = max(my, np.abs(np.abs(y)**2-Jy0).max())
            mw = max(mw, np.abs(np.abs(flow_chi(y, -1.0, eps))**2-Jw0).max())
    out.append((eps, my, mw))
    print("eps %.3f   osc J(y) %.3e (/eps^2 %.3f)   osc J(w) %.3e (/eps^4 %.3f)" % (eps, my, my/eps**2, mw, mw/eps**4))
e = np.array(out)
print("fitted orders:", np.polyfit(np.log(e[:, 0]), np.log(e[:, 1]), 1)[0], np.polyfit(np.log(e[:, 0]), np.log(e[:, 2]), 1)[0])
