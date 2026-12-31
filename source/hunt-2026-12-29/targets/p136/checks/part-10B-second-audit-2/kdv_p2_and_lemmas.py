# Numerical stress tests (evidence only):
#  1. Lemma 2.1(a) with the constant C_*^{j(r-j)/2}, C_*=2r-1, that the proof gives (real v), and for complex v;
#  2. (P2), (P3) for KdV, m=3,4 (densities from the exact computation), random data and wave packets with |u|_{H^2}<=M, growing N;
#     control: the functional int (d^m u)^2 with the direction d^2 f instead of d f (must grow like N^2);
#  3. Lemma 2.2(i), (ii) for m=2,3,4.
import numpy as np
import io, contextlib, runpy, sys
rng = np.random.default_rng(7)
def grid(G, l): return l*np.arange(G)/G, 2*np.pi*np.fft.fftfreq(G, 1/G)/l
def der(a, k, j): 
    s = np.fft.ifft((1j*k)**j*np.fft.fft(a, axis=-1), axis=-1); return s
# 1
worst = {}
for r in range(1, 7):
    for t in range(4000):
        N = int(rng.integers(1, 25)); G = 512; x, k = grid(G, 2*np.pi)
        c = np.zeros(G, complex); s = rng.uniform(-1, 6)
        z = (rng.normal(size=N)+1j*rng.normal(size=N))*np.arange(1, N+1.)**(-s)*rng.integers(0, 2, size=N)
        if rng.random() < .5: z = np.zeros(N, complex); z[-1] = 1; z[0] += rng.uniform(0, 1)
        c[1:N+1] = z; c[-1:-N-1:-1] = z.conj(); c[0] = rng.normal()*rng.integers(0, 2)
        v = (np.fft.ifft(c)*G).real
        if np.ptp(v) == 0: continue
        for j in range(1, r+1):
            q = 2*r/j; lhs = np.mean(np.abs(der(v, k, j).real)**q)**(1/q)
            rhs = (2*r-1)**(j*(r-j)/2)*np.abs(v).max()**(1-j/r)*np.mean(der(v, k, r).real**2)**(j/(2*r))
            worst[(r, j)] = max(worst.get((r, j), 0), lhs/rhs)
print('Lemma 2.1(a): max of lhs/rhs with the constant of the proof, r=1..6:', {k: round(v, 3) for k, v in sorted(worst.items())})
print('  all <= 1 (up to the grid error of the sup norm):', all(v <= 1.001 for v in worst.values()))

# 2: densities from kdv_exact.py
sys.argv = ['kdv_exact.py', '4']
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('kdv_exact.py')
v, scal, add, reduce_ibp = ns['v'], ns['scal'], ns['add'], ns['reduce_ibp']
def density(m):
    s = {}
    for i in range(2*m+1): s = add(s, ns['mul'](v[i], v[2*m-i]))
    Q = {a: x for a, x in scal(s, (-1)**m).items() if len(a) >= 3}
    return add({(m, m): 1}, reduce_ibp(Q, m))
def f(x, u): return np.sin(2*np.pi*x)+(0.7+np.cos(2*np.pi*x))*u+0.5*np.sin(4*np.pi*x+1)*u**2+u**3/3
for m in (3, 4):
    dens = density(m)
    for M in (5., 40.):
        for N in (8, 16, 32, 64, 128):
            G = 12*N; x, k = grid(G, 1.0); n = np.arange(1, N+1); K = 2*np.pi*n; best = np.zeros(5)
            for t in range(600):
                z = (rng.normal(size=N)+1j*rng.normal(size=N))*n**(-rng.uniform(0, 5))*rng.integers(0, 2, size=N)
                z[:3] += rng.uniform(0, 2)*(rng.normal(size=3)+1j*rng.normal(size=3))
                c0 = rng.integers(N//2, N+1); wd = rng.uniform(.5, 4)
                z += rng.uniform(0, 30)*np.exp(-((n-c0)/wd)**2)*np.exp(1j*(rng.uniform(0, 6.3)*n+rng.uniform(0, 6.3)))/N**2
                z *= M*rng.uniform(.3, 1)/np.sqrt(2*((1+K**2+K**4)*np.abs(z)**2).sum())
                c = np.zeros(G, complex); c[1:N+1] = z; c[-1:-N-1:-1] = z.conj(); u = (np.fft.ifft(c)*G).real
                D = [der(u, k, j).real for j in range(m+1)]; ff = f(x, u); V = [der(ff, k, j+1).real for j in range(m+2)]
                A2 = 1+sum(np.mean(d**2) for d in D)
                E = sum(q*np.mean(np.prod([D[i] for i in a], axis=0)) for a, q in dens.items())
                dE = sum(q*np.mean(V[a[i]]*np.prod([D[j] for l, j in enumerate(a) if l != i], axis=0)) for a, q in dens.items() for i in range(len(a)))
                top = 2*np.mean(V[m]*D[m]); ctrl = 2*np.mean(V[m+1]*D[m])
                best = np.maximum(best, [abs(dE)/A2, abs(E-np.mean(D[m]**2))/A2, abs(top)/A2, abs(ctrl)/A2, abs(ctrl)/A2/N])
            print('KdV m=%d M=%3.0f N=%3d: max |dE[df]|/(1+|u|^2)=%9.3f   max |E-|d^m u|^2|/(1+|u|^2)=%7.3f   Lemma 2.2(i): %8.3f   control (d^2 f): %10.1f  /N: %7.2f' % (m, M, N, *best), flush=True)
