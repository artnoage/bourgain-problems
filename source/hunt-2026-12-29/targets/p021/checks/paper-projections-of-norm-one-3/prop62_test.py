# Numerical illustration of Proposition 6.2: T f(zeta) = int f d mu_zeta, with an atom c(zeta) at phi(zeta) and other mass.
# We compute the matrix of b T a on A_k and the sizes of the negative moments int g phi^{ni} d sigma.
import numpy as np
rng = np.random.default_rng(2)
Q = 1 << 21
x = np.exp(2j*np.pi*(np.arange(Q)+0.5)/Q)
arg = np.angle(x)

def run(name, T, phi, c0, eta0, k, N, half, r, n):
    """T: callable, takes a function f (callable on T) and returns values on the grid x"""
    F = lambda z: ((1+np.conj(eta0)*z)/2)**N
    w = r
    Pw = (1-w*w)/np.abs(1-w*x)**2
    ind = np.abs(arg) < half
    sig = Pw*ind/Q
    v = lambda l: 1.0 if abs(l) <= k else 2-abs(l)/k
    ph = phi(x)
    Mat = np.zeros((2*k+1, k+1), complex)
    for i in range(k+1):
        Tf = T(lambda z: F(z)*z**(n*i))
        for l in range(2*k+1):
            Mat[l, i] = v(l)*np.sum(Tf*ph**(-n*l)*sig)
    E = Mat.copy()
    for i in range(k+1): E[i, i] -= c0
    # negative moments for random g in the ball of H^infinity
    neg = 0
    for _ in range(5):
        co = rng.normal(size=12)+1j*rng.normal(size=12)
        g = np.polyval(co, x); g /= np.abs(g).max()
        for i in range(1, 2*k+1):
            neg = max(neg, abs(np.sum(g*ph**(n*i)*sig)))
    print(f"{name:40s} 1-sigma(T)={1-sig.sum():.3f}  max|bTa-c0|={np.abs(E).max():.3f}  max|int g phi^(ni) dsigma|={neg:.3f}")

# T f = (f(z)+f(-z))/2 : atom 1/2 at zeta, and one at -zeta
T1 = lambda f: 0.5*(f(x)+f(-x))
# T f = h(z) f(z^2)-like: phi(zeta)=zeta^2
T2 = lambda f: 0.7*f(x**2)
# T f = f(0) + 0.5 z f(z): Lebesgue part and an atom
T3 = lambda f: np.mean(f(x)) + 0.5*x*f(x)
for (half, r, N, n) in [(0.03, 1-3e-3, 12, 20000), (0.01, 1-3e-4, 12, 100000), (0.003, 1-3e-5, 14, 0)]:
    if n == 0: continue
    print("order N -> arc -> w -> n:  N", N, " arc half length", half, " 1-|w| = %.0e" % (1-r), " n", n)
    run("average (f(z)+f(-z))/2, phi=id", T1, lambda z: z, 0.5, 1.0, 2, N, half, r, n)
    run("0.7 f(z^2), phi=z^2", T2, lambda z: z**2, 0.7, 1.0, 2, N, half, r, n)
    run("f(0)+0.5 z f, phi=id", T3, lambda z: z, 0.5, 1.0, 2, N, half, r, n)
