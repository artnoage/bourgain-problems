"""
Test 1: is exp(-F) really invariant for (7.11) and (7.25)?
We build the drift directly from the formula in the text (with FFTs, not from the structure -B grad F),
build the noise operator as a matrix on a large real basis, and test the stationary Fokker-Planck equation
    R := -div(beta) + beta.grad F - Tr(B D^2F) + (grad F)^T B grad F = 0,   B = (1/2) G G^T,
at random points.  The derivatives of beta and F are computed by high order central differences.
Also: the constants 2*kappa, the gradient, and the formulas for a and b.
"""
import numpy as np
rng = np.random.default_rng(1)

def setup(L, K, k, nx):
    # frequencies n in Z/L, |n|<=K ; grid on [0, 2 pi L)
    nmax = int(round(K*L))
    modes = np.arange(-nmax, nmax+1)/L
    x = 2*np.pi*L*np.arange(nx)/nx
    E = np.exp(1j*np.outer(x, modes))/np.sqrt(2*np.pi*L)   # columns orthonormal in L^2(T_L)
    dx = 2*np.pi*L/nx
    return modes, x, E, dx

def run(L, K, k, p, kappa=None, rho=None, nx=512, trials=3):
    modes, x, E, dx = setup(L, K, k, nx)
    allfreq = np.fft.fftfreq(nx, d=1.0/nx)/L
    def mult(sym, f):
        return np.fft.ifft(np.fft.fft(f)*sym(allfreq))
    A   = lambda f: mult(lambda q: (1+q**2)**(-k), f)
    Ah  = lambda f: mult(lambda q: (1+q**2)**(-k/2), f)
    N = len(modes)
    to_f = lambda c: E@c
    proj = lambda f: (E.conj().T@f)*dx         # coefficients of Pi f
    dxx = lambda f: mult(lambda q: -q**2, f)
    Pi = lambda f: E@proj(f)
    def split(c): return np.concatenate([c.real, c.imag])
    def join(r):  return r[:N]+1j*r[N:]
    def F(r):
        v = to_f(join(r))
        c = join(r)
        return 0.5*np.sum((1+modes**2)*abs(c)**2) + np.sum(abs(v)**(p+1))*dx/(p+1)
    def drift(r):
        v = to_f(join(r))
        f = abs(v)**(p-1)*v
        nab = v - dxx(v) + Pi(f)
        if rho is None:
            d = 1j*dxx(v) - 1j*Pi(f) - kappa*A(nab)
        else:
            rr = rho(x, L)
            d = 1j*dxx(v) - 1j*Pi(f) - Pi(rr*A(rr*nab))
        return split(proj(d))
    # noise operator on a real orthonormal basis e_n, i e_n of a larger space
    nbig = nx//2-2
    G = np.zeros((2*N, 2*(2*nbig+1)))
    for j, nn in enumerate(range(-nbig, nbig+1)):
        e = np.exp(1j*nn/L*x)/np.sqrt(2*np.pi*L)
        for s, ph in enumerate([1, 1j]):
            if rho is None:
                g = np.sqrt(2*kappa)*Ah(ph*e)
            else:
                g = np.sqrt(2)*rho(x, L)*Ah(ph*e)
            G[:, 2*j+s] = split(proj(g))
    B = 0.5*G@G.T
    out = []
    for _ in range(trials):
        r0 = split((rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(1+modes**2))
        h = 1e-3
        co = np.array([1/280, -4/105, 1/5, -4/5, 0, 4/5, -1/5, 4/105, -1/280])  # 8th order first derivative
        st = np.arange(-4, 5)
        def grad(fun, r):
            res = []
            for i in range(2*N):
                e = np.zeros(2*N); e[i] = 1
                res.append(sum(c*fun(r+s*h*e) for c, s in zip(co, st) if c != 0)/h)
            return np.array(res)
        g = grad(F, r0)
        # analytic gradient according to the text
        v = to_f(join(r0)); f = abs(v)**(p-1)*v
        gtext = split(proj(v-dxx(v)+Pi(f)))
        J = grad(drift, r0)           # J[i] = d_i beta
        div = np.trace(J)
        def gradF(r):
            v = to_f(join(r)); f = abs(v)**(p-1)*v
            return split(proj(v-dxx(v)+Pi(f)))
        H = grad(gradF, r0)
        b = drift(r0)
        R = -div + b@g - np.trace(B@H) + g@B@g
        scale = abs(div)+abs(b@g)+abs(np.trace(B@H))+abs(g@B@g)
        out.append((abs(R)/scale, np.max(abs(g-gtext))/np.max(abs(g))))
    return out

rho = lambda x, L: 0.5 + 0.3*np.cos(x/L) + 0.15*np.sin(2*x/L)   # periodic, vanishes nowhere (>=0.05)
rho0 = lambda x, L: 0.5*(1-np.cos(x/L))                          # vanishes at x=0
if __name__ == "__main__":
    for (L, K, k, p) in [(1, 2, 1, 2), (1, 2, 1, 3), (1, 2, 2, 4.5), (2, 1, 3, 7), (1, 3, 1, 7)]:
        print("J'", (L, K, k, p), run(L, K, k, p, kappa=0.37))
        print("K'", (L, K, k, p), run(L, K, k, p, rho=rho))
        print("K' (rho=0 at a point)", (L, K, k, p), run(L, K, k, p, rho=rho0))
    # control experiment: wrong factor in the noise must be detected
    L, K, k, p = 1, 2, 1, 3
    import types
    print("formulas for a,b:")
    for p in (2, 2.5, 3, 7):
        th, wq = np.polynomial.legendre.leggauss(400); th = (th+1)/2; wq = wq/2
        u = rng.normal()+1j*rng.normal(); v = rng.normal()+1j*rng.normal()
        ut = u+th*(v-u)
        a = (p+1)/2*np.sum(wq*abs(ut)**(p-1)); b = (p-1)/2*np.sum(wq*abs(ut)**(p-3)*ut**2)
        lhs = abs(v)**(p-1)*v-abs(u)**(p-1)*u
        print(p, abs(lhs-(a*(v-u)+b*np.conj(v-u))))
