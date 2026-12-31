# Proposition B (second derivation) for T = conditional expectation E(.|u), u Blaschke product of degree 3, u(0)=0.
# mu_zeta = sum over the 3 preimages eta of u(zeta), weights 1/|u'(eta)|.  phi(zeta) = next preimage (not an inner function).
# a(z^i) = F z^{ni}, b(g) = sum_{0<=l<=2k} V_l z^l int g phi^{-nl} dsigma, sigma = 1_O P_w m.
import numpy as np
a, b = 0.5+0.2j, -0.3+0.4j
def A(t):
    s = t.copy(); z = np.exp(1j*t)
    for c in (a, b): s = s + t + 2*np.angle(1-c*np.conj(z))
    return s
def dA(t):
    z = np.exp(1j*t); return 1+sum((1-abs(c)**2)/abs(z-c)**2 for c in (a,b))
def solve(t, shift):
    s = t+shift/3.0
    for _ in range(200):
        s = s-np.clip((A(s)-A(t)-shift)/dA(s), -0.3, 0.3)
    assert np.max(abs(A(s)-A(t)-shift)) < 1e-9
    return s
th0 = 2.0
def V(l,k): l=abs(l); return 1.0 if l<=k else (2-l/k if l<=2*k else 0.0)
for k, N, d, n in [(2,60,1e-3,4000),(2,200,2e-4,30000),(4,400,1e-4,60000)]:
    half = 60*d
    M = 400001
    t = th0+np.linspace(-half, half, M); h = t[1]-t[0]
    s1, s2 = solve(t, 2*np.pi), solve(t, 4*np.pi)
    w = (1-d)*np.exp(1j*th0)
    sig = (1-abs(w)**2)/abs(1-np.conj(w)*np.exp(1j*t))**2*h/(2*np.pi)
    s10 = solve(np.array([th0]), 2*np.pi)[0]; eta0 = np.exp(1j*s10); c0 = 1/dA(np.array([s10]))[0]
    F = lambda th: ((1+np.conj(eta0)*np.exp(1j*th))/2)**N
    phi = np.exp(1j*s1)
    def TF(m): return sum(F(s)*np.exp(1j*m*s)/dA(s) for s in (t, s1, s2))      # T(F z^m) on O
    err = 0
    for i in range(k+1):
        g = TF(n*i)
        for l in range(2*k+1):
            co = V(l,k)*np.sum(g*np.exp(-1j*n*l*s1)*sig)
            err = max(err, abs(co-(c0 if i==l else 0)))
    x = np.exp(2j*np.pi*np.arange(720)/720)
    nb = max(np.sum(abs(sum(V(l,k)*(xx*np.exp(-1j*n*s1))**l for l in range(-2*k,2*k+1)))*sig) for xx in x[::24])
    print(f"k={k} N={N} 1-|w|={d:g} n={n}: sigma(T)={sig.sum():.4f} c0={c0:.4f} max coefficient error={err:.2e} main part of the bound for |b|: {nb:.3f}")
