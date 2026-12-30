"""Side claims.
D. Proposition S1 without hypothesis (4): cut the circle at c_2; there u_l = 1, v_l = 0 for all l, so (S.2) is trivial.
E. Symmetric double kink: q odd, k even about 0, third formula with the sign  U_l = -2 sqrt(|q|(1-|q|)) gamma_l.
   Then f(-x) = conj f(x) (theta odd) and wind f = -2.
F. S1 applied to a pair with winding -1: test that no centre of symmetry can exist (illustration of the parity obstruction):
   quantity  u(x0)... we just verify the identities used in the proof on random functions with the band pattern.
"""
import numpy as np
gam = np.array([1., 0, -1, 0]); sig = np.array([0., 1, 0, -1]); dlt = np.array([1., -1, 1, -1])

def UV(q, k, c=1.0):
    a = np.abs(q); s = 2*np.sqrt(np.clip(a*(1-a), 0, None))
    U = np.where(q > 0, s*sig[:, None], c*s*gam[:, None]); V = q+(1-a)*dlt[:, None]
    z = k != 0
    return np.where(z, k, U), np.where(z, np.sqrt(np.clip(1-k*k, 0, None))*dlt[:, None], V)

def wind(f):
    d = np.angle(np.roll(f, -1)/f)
    return d.sum()/(2*np.pi), np.abs(d).max()

def report(name, f, q, k):
    N = len(q); u, v = f.real, f.imag; n = np.arange(4*N)
    fu, fv = np.fft.fft(u)/(4*N), np.fft.fft(v)/(4*N)
    w, big = wind(f)
    print(name, ': max||f|-1| = %.1e  wind = %.10f (max step %.3f)  max_{4 !| n}|u^v^| = %.1e  u^(4j)=k^(j): %.1e  v^(4j)=q^(j): %.1e'
          % (np.abs(np.abs(f)-1).max(), w, big, np.abs(fu*fv)[n % 4 != 0].max(),
             np.abs(fu[::4]-np.fft.fft(k)/N).max(), np.abs(fv[::4]-np.fft.fft(q)/N).max()))

N = 2**18
y = np.arange(N)/N
bump = lambda a, b: np.where((y > a) & (y < b), np.sin(np.pi*(y-a)/(b-a))**2, 0)

# ---- D: y = 0 is the point c_2.  [0,.06] = [c_2,c_3]; no interval with q=k=0 except isolated points
q = np.zeros(N); k = np.zeros(N)
k = np.where(y <= .06, 1.0, k)
m = (y > .06) & (y < .2); k = np.where(m, np.cos(np.pi/2*(y-.06)/.14)**2, k)      # 1 -> 0
q = q + .9*bump(.2, .3) - .95*bump(.3, .45); k = k - 1.0*bump(.45, .6) + .7*bump(.6, .7); q = q - .5*bump(.7, .8)
c0, c1 = .8, .9
m = (y >= c0) & (y <= c1); q = np.where(m, np.sin(np.pi/2*(y-c0)/(c1-c0)), q)      # cos b, b from -pi/2 to 0
K = y > c1; b = np.pi/2*(y-c1)/(1-c1)+.9*np.sin(np.pi*(y-c1)/(1-c1))**2
q = np.where(K, np.cos(b), q); k = np.where(K, np.sin(b), k)
kk = np.where(K, 0, k)
U, V = UV(q, kk)
U[:, K] = np.sin(b)[K]; V[:, K] = np.cos(b)[K]
f = (U+1j*V).reshape(-1)
report('D. no free interval I, cut at c_2', f, q, k)
print('   values of the four sheets at y=0:', U[:, 0], V[:, 0], ' at y -> 1:', U[:, -1].round(4), V[:, -1].round(4))
print('   length of {q=k=0} on the grid:', np.mean((np.abs(q) < 1e-14) & (np.abs(k) < 1e-14)))
print('   sheet increments / pi:', [round(float(np.angle(np.append(F[1:], 1.0)/F).sum()/np.pi), 6) for F in (U+1j*V)])

# ---- E: symmetric double kink centred at 0
yy = np.where(y > .5, y-1, y)      # representative in (-1/2,1/2]
q = np.zeros(N); k = np.zeros(N)
C0, C1, C2 = -.2, -.12, -.05
def left(t):
    """(q,k) on t in [-1/2,0]"""
    Q = np.zeros_like(t); H = np.zeros_like(t)
    H = np.where(t >= C2, 1.0, H)
    m = (t >= C1) & (t < C2); b = np.pi/2*(t-C1)/(C2-C1)+.8*np.sin(np.pi*(t-C1)/(C2-C1))**2
    Q = np.where(m, np.cos(b), Q); H = np.where(m, np.sin(b), H)
    m = (t >= C0) & (t < C1); Q = np.where(m, np.sin(np.pi/2*(t-C0)/(C1-C0)), Q)
    bp = lambda a, b: np.where((t > a) & (t < b), np.sin(np.pi*(t-a)/(b-a))**2, 0)
    Q = Q + .8*bp(-.3, -.22) - .6*bp(-.38, -.3)
    H = H + np.where(t < -.4, .9*np.sin(np.pi*(t+.4)/.2)**2, 0)*1.0      # even about 1/2
    return Q, H
t = -np.abs(yy); Q, H = left(t)
q = np.where(yy > 0, -Q, Q); k = H
kinkmask = (np.abs(yy) >= .05) & (np.abs(yy) <= .12)
U, V = UV(q, np.where(kinkmask, 0, k), c=-1.0)
U[:, kinkmask] = k[kinkmask]; V[:, kinkmask] = q[kinkmask]
f = (U+1j*V).reshape(-1)
report('E. symmetric double kink', f, q, k)
fm = np.roll(f[::-1], 1)     # f(-x)
print('   max |f(-x) - conj f(x)| = %.2e ;  q odd: %.1e, k even: %.1e' % (np.abs(fm-np.conj(f)).max(),
      np.abs(np.roll(q[::-1], 1)+q).max(), np.abs(np.roll(k[::-1], 1)-k).max()))
print('   f(0), f(1/4), f(1/2), f(3/4) =', f[[0, N, 2*N, 3*N]])

# ---- F: identities used in the parity obstruction, for random trigonometric polynomials with the band pattern
rng = np.random.default_rng(5)
worst = 0
for _ in range(200):
    nu = [n for n in range(0, 40) if n % 4 != 2]; nv = [n for n in range(1, 40) if n % 2 == 0]
    a = rng.normal(size=len(nu)); b = rng.normal(size=len(nv))
    uf = lambda x: sum(ai*np.cos(2*np.pi*n*x) for ai, n in zip(a, nu))      # even
    vf = lambda x: sum(bi*np.sin(2*np.pi*n*x) for bi, n in zip(b, nv))      # odd
    worst = max(worst, abs(vf(.25)), abs(vf(0)), abs(vf(.5)), abs(uf(0)+uf(.5)-2*uf(.25)))
print('F. v(0)=v(1/4)=v(1/2)=0 and u(0)+u(1/2)=2u(1/4) for u even with no n=2 mod 4, v odd with even n only: max error %.1e' % worst)
