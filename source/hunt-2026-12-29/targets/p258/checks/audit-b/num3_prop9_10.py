"""Prop 9 (case A, B) for the real Dirichlet solution, with arbitrary V to the left of x; (2.2) as a measure bound for several pairs;
tests of 'does it prove too much': V=0 pattern, periodic potentials containing one pattern per period."""
import numpy as np, math
from numba import njit, prange
rng = np.random.default_rng(11)

@njit(parallel=True)
def logR(V, Es, marks):
    """log R_E(n) for n in marks (sorted), Dirichlet solution, for all E"""
    out = np.zeros((len(Es), len(marks)))
    for e in prange(len(Es)):
        E = Es[e]; a = 0.0; b = 1.0; L = 0.0; j = 0   # a=psi(n), b=psi(n+1), n=0
        n = 0
        while j < len(marks) and marks[j] == 0:
            out[e, j] = 0.0; j += 1
        while j < len(marks):
            n += 1
            a, b = b, (E-V[n])*b-a
            if n % 16 == 0 or n == marks[j]:
                r = math.sqrt(a*a+b*b); L += math.log(r); a /= r; b /= r
            while j < len(marks) and marks[j] == n:
                out[e, j] = L; j += 1
    return out

def grid(lo, hi, n): return lo+(np.arange(n)+rng.random(n))*(hi-lo)/n

def pattern(V, x, K, m, vals):
    V[x+1:x+K**m+1] = 0
    for i in range(1, m+1): V[x+K**i] = vals[i-1]

print('--- (2.2): |{R(b)<=delta R(a)}| against 2 pi delta^2 (line [-6,6], Monte Carlo 4e5 energies), V random in {-1,0,1}')
V = rng.choice([-1., 0., 1.], 401)
Es = grid(-6, 6, 400000)
marks = np.array([0, 1, 5, 40, 41, 80, 200, 400])
LR = logR(V, Es, marks)
worst = 0
for i in range(len(marks)):
    for j in range(i+1, len(marks)):
        for d in [.8, .5, .2, .1, .05]:
            me = 12*np.mean(LR[:, j]-LR[:, i] <= math.log(d))
            worst = max(worst, me/(2*math.pi*d*d))
print('   largest ratio measure/(2 pi delta^2):', round(worst, 4), '(must be <=1 up to Monte Carlo error)')

print('--- Prop 9 B: I=[-1.5,1.5], random V in {-1,0,1} to the left of x')
for K, mmax, x in [(8, 5, 0), (8, 5, 37), (8, 5, 3000), (16, 4, 500), (4, 7, 500)]:
    for lam in [1.0]:
        N = x+K**mmax+1
        V = np.zeros(N+1); V[1:x+1] = lam*rng.choice([-1., 0., 1.], x)
        vals = lam*rng.choice([-1., 1.], mmax)
        res = []
        pattern(V, x, K, mmax, vals)
        # the pattern of level m starting at x is contained in the pattern of level mmax: marks x, x+K^i
        marks = np.array([x]+[x+K**i for i in range(1, mmax+1)])
        n = 200000 if K**mmax+x < 2e4 else 60000
        Es = grid(-1.5, 1.5, n)
        LR = logR(V, Es, marks)
        for m in range(1, mmax+1):
            g = LR[:, m]-LR[:, 0]
            res.append((m, round(float(np.mean(g)), 3), round(float(3*np.mean(g < 0)), 3), round(float(3*np.mean(g < 0.05*m)), 3)))
        print('K=%d x=%d lam=%.1f: (m, mean log growth, |{growth<1}|, |{growth<e^{0.05m}}|):' % (K, x, lam), res)

print('--- expected mean growth per bump: average of (1/2)log(1+lam^2/(4-E^2)) on [-1.5,1.5] =',
      np.mean(0.5*np.log(1+1/(4-np.linspace(-1.5, 1.5, 3001)**2))))

print('--- Prop 9 A: I=[2.05,3]')
K, m, x = 4, 5, 200
V = np.zeros(x+K**m+2); V[1:x+1] = rng.choice([-1., 0., 1.], x); pattern(V, x, K, m, rng.choice([-1., 1.], m))
Es = grid(2.05, 3, 100000)
LR = logR(V, Es, np.array([x]+[x+K**i for i in range(1, m+1)]))
print('   |{log growth < m}| for m=1..5:', [round(float(.95*np.mean(LR[:, i]-LR[:, 0] < i)), 5) for i in range(1, m+1)])

print('--- too much? V=0 pattern (vals 0): growth')
K, m, x = 8, 4, 300
V = np.zeros(x+K**m+2); V[1:x+1] = rng.choice([-1., 0., 1.], x)
Es = grid(-1.5, 1.5, 100000)
LR = logR(V, Es, np.array([x, x+K**m]))
g = LR[:, 1]-LR[:, 0]
print('   mean', np.mean(g), 'max |g|', np.max(np.abs(g)))

print('--- periodic potential, one pattern of level m per period P=K^m: measure of energies in I in the bands |trace|<=2')
@njit(parallel=True)
def bands(V, P, Es):
    c = np.zeros(len(Es))
    for e in prange(len(Es)):
        E = Es[e]; a, b, cc, d = 1.0, 0.0, 0.0, 1.0; L = 0.0
        for n in range(1, P+1):
            a, b, cc, d = (E-V[n])*a-cc, (E-V[n])*b-d, a, b
            if n % 16 == 0:
                r = max(abs(a), abs(b), abs(cc), abs(d)); a /= r; b /= r; cc /= r; d /= r; L += math.log(r)
        c[e] = math.log(abs(a+d)+1e-300)+L
    return c
for K, m in [(8, 1), (8, 2), (8, 3), (8, 4), (8, 5)]:
    P = K**m; V = np.zeros(P+1)
    for i in range(1, m+1): V[K**i] = 1.0
    t = bands(V, P, grid(-1.5, 1.5, 200000 if m < 5 else 60000))
    print('   K=%d m=%d: |I cap bands| = %.4f of 3' % (K, m, 3*np.mean(t <= math.log(2))))
