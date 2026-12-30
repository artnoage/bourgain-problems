"""End-to-end numerical test of Sections 2, 3, 5 and 9 (floating point, no proof):
the N-mode Galerkin system (3.1) of the wave equation with a potential V_v, eigenfunctions computed from the matrix (2.1).
The iteration (5.3), (5.6) is carried out as a power series in the coupling constant eps up to the order p (all k != 0 removed),
the torus u = Phi_0 o Phi_1 o z_0 is evaluated as in (9.2), (9.6), and it is compared with a direct integration of (3.1).
Checked: (1) u(theta + t omega) solves (3.1) over a long time, while the linear torus does not; (2) the error scales with the
expected power of A^2; (3) the actions are A_j^2 to the order of the truncation."""
import itertools, math, sys
import numpy as np
from math import comb, factorial
from scipy.integrate import solve_ivp

N = 3
p = int(sys.argv[1]) if len(sys.argv) > 1 else 3
v = np.array([0.031, -0.023, 0.041])

# ---------- linear operator
L = 80
def W(j, l):
    f = lambda a: v[a-1] if 1 <= a <= len(v) else 0.0
    r = 0.0
    if (j+l) % 2 == 0: r += f((j+l)//2)
    if (j-l) % 2 == 0: r -= f(abs(j-l)//2)
    return r
A0 = np.array([[W(j, l) for l in range(1, L+1)] for j in range(1, L+1)]) + np.diag(np.arange(1, L+1)**2.0)
ew, ev = np.linalg.eigh(A0)
lam = np.sqrt(ew[:N]); vec = ev[:, :N] * np.sign(np.diag(ev)[:N])
xs = (np.arange(2048) + 0.5) * np.pi / 2048
psi = np.sqrt(2/np.pi) * np.sin(np.outer(xs, np.arange(1, L+1))) @ vec       # psi[x, j]
Om = np.einsum('xa,xb,xc,xd->abcd', psi, psi, psi, psi, optimize=True) * np.pi / 2048

# ---------- polynomials: dict exponent tuple (z_1..z_N, zb_1..zb_N) -> complex
def padd(a, b, s=1.0):
    r = dict(a)
    for k, w in b.items(): r[k] = r.get(k, 0) + s*w
    return r
def pmul(a, b, r, s):
    for k, x in a.items():
        for l, y in b.items():
            m = tuple(map(int.__add__, k, l)); r[m] = r.get(m, 0) + s*x*y
def pder(a, i):
    r = {}
    for k, x in a.items():
        if k[i]:
            l = list(k); l[i] -= 1; r[tuple(l)] = x*k[i]
    return r
def br(F, G):
    r = {}
    for j in range(N):
        pmul(pder(F, j), pder(G, N+j), r, -1j)
        pmul(pder(F, N+j), pder(G, j), r, 1j)
    return {k: x for k, x in r.items() if abs(x) > 1e-30}

def run(A2, theta, T, p):
    z = (0,)*N
    def to_basis(a):
        out = {}
        for e, x in a.items():
            k = tuple(e[j]-e[N+j] for j in range(N)); cc = [min(e[j], e[N+j]) for j in range(N)]
            for m in itertools.product(*[range(c+1) for c in cc]):
                f = 1.0
                for j in range(N): f *= comb(cc[j], m[j]) * A2[j]**(cc[j]-m[j])
                out[(k, m)] = out.get((k, m), 0) + x*f
        return out
    def from_basis(s):
        out = {}
        for (k, m), x in s.items():
            for c in itertools.product(*[range(q+1) for q in m]):
                f = 1.0; e = [0]*(2*N)
                for j in range(N):
                    f *= comb(m[j], c[j]) * (-A2[j])**(m[j]-c[j])
                    e[j] = c[j] + max(k[j], 0); e[N+j] = c[j] + max(-k[j], 0)
                out[tuple(e)] = out.get(tuple(e), 0) + x*f
        return out
    proj = lambda a, lo, hi: from_basis({k: x for k, x in to_basis(a).items() if lo <= sum(k[1]) <= hi and not (k[0] == z and sum(k[1]) == 0)})
    kpart = lambda a, zero: {e: x for e, x in a.items() if (all(e[j] == e[N+j] for j in range(N))) == zero}
    ZERO = lambda: [dict() for _ in range(p+1)]
    def gbr(f, g):
        r = ZERO()
        for a in range(p+1):
            for b in range(p+1-a):
                if f[a] and g[b]: r[a+b] = padd(r[a+b], br(f[a], g[b]))
        return r
    gadd = lambda f, g, s=1.0: [padd(x, y, s) for x, y in zip(f, g)]
    PP = {}
    pre = (2*lam)**(-0.5)
    for js in itertools.product(range(N), repeat=4):
        b = 0.25 * Om[js] * np.prod(pre[list(js)])
        for sg in itertools.product((0, 1), repeat=4):
            e = [0]*(2*N)
            for j, g in zip(js, sg): e[j+N*g] += 1
            PP[tuple(e)] = PP.get(tuple(e), 0) + b
    E = ZERO(); Q = ZERO(); E[1] = proj(PP, 0, 1); Q[1] = proj(PP, 2, 99)
    om = np.zeros((N, p+1)); om[:, 0] = lam
    def div(f):
        r = ZERO()
        for a in range(p+1):
            for e, x in f[a].items():
                k = np.array([e[j]-e[N+j] for j in range(N)])
                if not k.any(): continue
                d = k @ om
                inv = np.zeros(p+1); inv[0] = 1/d[0]
                for i in range(1, p+1): inv[i] = -sum(d[b]*inv[i-b] for b in range(1, i+1))/d[0]
                for b in range(p+1-a): r[a+b][e] = r[a+b].get(e, 0) + 1j*x*inv[b]
        return r
    Fs = []
    nsteps = 1
    while 2**nsteps <= p: nsteps += 1
    for step in range(nsteps):
        F0 = div([proj(x, 0, 0) for x in E])
        Y = gadd(E, [proj(x, 1, 1) for x in gbr(Q, F0)])
        F = div(Y); Fs.append(F)
        YR = [kpart(x, False) for x in Y]
        Wt = gbr(E, F); cur = gadd(E, Q)
        for l in range(1, p+1):
            cur = gbr(cur, F)
            if l >= 2: Wt = gadd(Wt, cur, 1/factorial(l))
        cur = YR
        for l in range(2, p+1):
            cur = gbr(cur, F); Wt = gadd(Wt, cur, -1/factorial(l))
        QF = gbr(Q, F)
        for a in range(p+1):
            y0 = to_basis(kpart(Y[a], True))
            for j in range(N):
                om[j, a] += y0.get((z, tuple(int(i == j) for i in range(N))), 0).real if y0 else 0
        E = [proj(x, 0, 1) for x in Wt]
        Q = gadd(gadd(Q, [proj(x, 2, 99) for x in QF]), [proj(x, 2, 99) for x in Wt])
        mx = [max([abs(x)*np.prod([A2[j]**(0.5*(e[j]+e[N+j])) for j in range(N)]) for e, x in E[a].items()] or [0]) for a in range(p+1)]
        print('   step', step, 'size of E on the torus by orders of eps:', ' '.join('%.1e' % m for m in mx))
    # coordinates of u = Phi_0 o Phi_1 o ... o z_0
    comps = []
    for i in range(2*N):
        e = [0]*(2*N); e[i] = 1
        g = ZERO(); g[0] = {tuple(e): 1.0}
        for F in Fs:
            cur = g; tot = g
            for l in range(1, p+1):
                cur = gbr(cur, F); tot = gadd(tot, cur, 1/factorial(l))
            g = tot
        co = {}
        for x in g: co = padd(co, x)
        ex = np.array(list(co.keys())); cf = np.array(list(co.values()))
        comps.append((ex, cf))
    A = np.sqrt(np.array(A2))
    def u(th):                                                # th: array (..., N)
        z0 = np.concatenate([A*np.exp(-1j*th), A*np.exp(1j*th)], axis=-1)
        return np.stack([np.exp(np.log(z0) @ ex.T) @ cf for ex, cf in comps], axis=-1)
    def yp(w):
        zz, zb = w[..., :N], w[..., N:]
        return (zz+zb)/np.sqrt(2*lam), (zz-zb)*np.sqrt(lam/2)/1j
    w = om.sum(axis=1)
    y0, p0 = yp(u(theta))
    def rhs(t, s):
        y, q = s[:N], s[N:]
        yy = psi @ y
        return np.concatenate([q, -lam**2*y - (psi.T @ yy**3)*np.pi/2048])
    # fast right side by the tensor Omega
    def rhs(t, s):
        y, q = s[:N], s[N:]
        return np.concatenate([q, -lam**2*y - np.einsum('abcd,b,c,d->a', Om, y, y, y, optimize=True)])
    ts = np.linspace(0, T, 41)
    sol = solve_ivp(rhs, (0, T), np.concatenate([y0.real, p0.real]), method='DOP853', t_eval=ts, rtol=1e-13, atol=1e-17)
    yt, pt = yp(u(theta + ts[:, None]*w))
    scale = np.sqrt(2/lam)*A
    err = np.max(np.abs(sol.y[:N].T - yt)/scale); errlin = np.max(np.abs(sol.y[:N].T - scale*np.cos(theta+ts[:, None]*lam))/scale)
    im = max(np.abs(yt.imag).max(), np.abs(pt.imag).max())
    # actions
    acts = []
    M = 64
    for j in range(N):
        th = np.tile(theta, (M, 1)); th[:, j] = 2*np.pi*np.arange(M)/M
        yy, pp = yp(u(th))
        freq = np.fft.fftfreq(M, 1/M)
        dy = np.fft.ifft(np.fft.fft(yy, axis=0)*(1j*freq)[:, None], axis=0)
        acts.append((pp*dy).sum(axis=1).mean().real)
    acts = np.array(acts)
    print('   omega-lambda: ', w-lam, ' relative error of the solution up to T=%g: %.2e  (linear torus: %.2e), imaginary part %.1e' % (T, err, errlin, im))
    print('   actions/A_j^2 - 1:', acts/np.array(A2)-1)
    return err, np.max(np.abs(acts/np.array(A2)-1))

print('lambda =', lam, ' smallest |k.lambda| for even |k|_1 <= %d:' % (2*p+2),
      min(abs(np.dot(k, lam)) for k in itertools.product(range(-2*p-2, 2*p+3), repeat=N) if any(k) and sum(map(abs, k)) <= 2*p+2 and sum(k) % 2 == 0))
theta = np.array([0.7, 2.1, -1.3])
old = None
for a in (8e-4, 4e-4, 2e-4):
    A2 = [a, a*0.3, a*0.05]
    print('A_j^2 =', A2)
    e = run(A2, theta, 3000.0, p)
    if old: print('   ratio of the errors when A^2 is halved: solution %.1f, actions %.1f   (expected about 2^%d = %d, or 2^%d = %d for a frequency error)' %
                  (old[0]/e[0], old[1]/e[1], p+1, 2**(p+1), p+1, 2**(p+1)))
    old = e
