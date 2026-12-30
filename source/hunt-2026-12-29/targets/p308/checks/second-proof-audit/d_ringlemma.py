"""Abstract test of Prop. 7.1 and Prop. 8.2 (own model, not the author's).

Cluster C = {0,e,1,2} with a real symmetric Z# whose row e is (-1 at 0, E at e, -1 at 1, 0),
phi^0 = (1, .7, -.6, .45);  N ring variables, ring coupling B (N x C, column e = 0) of size ~ eps,
exterior: Sigma = complex symmetric N x N, Im Sigma >= 0 (possibly almost real, resonant with the ring).
Xi(V_Z) = B^T (diag(V_Z) + A' - Sigma)^{-1} B ; kappa-row for ring vector g: G_{Z0} = -(L_Z^{-1} B) X^{-1} e_0.
T = sigma * t^* P t, t = G_{Z0}; sup over sources P = largest generalised eigenvalue.

Densities: f = P_w(v-v2) b 1_W / Z_w with b = indicator of a set with gaps at all dyadic scales near v2 but density one at v2;
a = indicator-like weight on a gappy set near V_0^0.
Expectation over phi on a grid in the box (subset cal W), over V_Z: exact in one variable by fine quadrature adapted to poles,
Monte Carlo / tensor quadrature for N=2.
"""
import numpy as np, scipy.linalg as sl, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

E = 0.0
C = 4
phi0 = np.array([1, .7, -.6, .45])
Zs = np.array([[0.3, -1, .25, -.4], [-1, 0, -1, 0], [.25, -1, -.2, .5], [-.4, 0, .5, .1]])
h1 = 0.1
v2 = 0.2371
w = 1/64; h = 1/4

def gapset(center, scale, frac, rng, levels=14):
    """list of gaps: at each dyadic distance 2^-k*scale from center remove a sub-interval of relative length frac(k)"""
    gaps = []
    for k in range(levels):
        d = scale*2.0**-k
        for s in (-1, 1):
            f = frac(k)
            u = rng.uniform(0, 1-f)
            lo = center+s*d*(0.5+0.5*u); hi = center+s*d*(0.5+0.5*(u+f))
            gaps.append((min(lo, hi), max(lo, hi)))
    return np.array(gaps)

def indicator(v, gaps):
    m = np.ones_like(v, bool)
    for lo, hi in gaps: m &= ~((v > lo) & (v < hi))
    return m

gb = gapset(v2, 2*h, lambda k: 0.25/(1+k)**0.7, rng)

def quad_v(poles, widths):
    """nodes/weights on W=[v2-h, v2+2h] resolved near v2 and the poles and at the gap ends"""
    lo, hi = v2-h, v2+2*h
    pts = [np.array([lo, hi, v2]), gb.ravel()]
    for c, s in list(zip(poles, widths))+[(v2, w)]:
        t = np.geomspace(max(s, 1e-14)*3e-2, 1.0, 45)
        pts += [np.array([c]), c+t, c-t]
    g = np.unique(np.concatenate(pts)); g = g[(g >= lo) & (g <= hi)]
    a, b = g[:-1], g[1:]
    x, wt = np.polynomial.legendre.leggauss(3)
    v = (0.5*(a+b)[:, None]+0.5*(b-a)[:, None]*x).ravel(); ww = (0.5*(b-a)[:, None]*wt).ravel()
    keep = indicator(v, gb)
    v, ww = v[keep], ww[keep]
    return v, ww*(w/np.pi)/((v-v2)**2+w**2)

phi_axis = np.linspace(-h1, h1, 5)
PH = np.array([[1, phi0[1]+a, phi0[2]+b, phi0[3]+c] for a in phi_axis for b in phi_axis for c in phi_axis])
Zphi = PH@Zs.T
Vb = Zphi[:, 1:]/PH[:, 1:]
cc = Zphi[:, 0]
V00 = (Zs@phi0)[0]
Mphi = np.zeros((len(PH), C, C)); Mphi[:] = -Zs
Mphi[:, 0, 0] += cc
for i in range(3): Mphi[:, i+1, i+1] += Vb[:, i]
ga = gapset(V00, 1.0, lambda k: 0.25/(1+k)**0.7, rng)

# root weight a: explicit from Lemma 3.1 for a finite union of intervals
def make_A():
    # A = [V00-1, V00+1] minus gaps -> union of intervals
    edges = [V00-1]
    gs = ga[np.argsort(ga[:, 0])]
    iv = []; cur = V00-1
    for lo, hi in gs:
        if lo > cur: iv.append((cur, lo))
        cur = max(cur, hi)
    if cur < V00+1: iv.append((cur, V00+1))
    return np.array(iv)
Aint = make_A()
def calA(zeta):
    zeta = np.asarray(zeta, complex)
    hh = np.zeros_like(zeta)
    for lo, hi in Aint: hh += (np.log(hi-zeta)-np.log(lo-zeta))/(np.pi*1j)
    ww = np.exp(1j*np.pi*hh/2)
    return np.pi*(ww-1)/(ww+1)

def evaluate(params, N, sigma, eps, S, detail=False):
    """returns r1 = sup_P E[T;|Xi|>=S]/E T,  r2 = sup_P E[|mu|T]/E T"""
    p = params.reshape(-1)
    k = 0
    def take(n):
        nonlocal k; r = p[k:k+n]; k += n; return r
    B = np.zeros((N, C)); B[:, [0, 2, 3]] = eps*np.tanh(take(3*N)).reshape(N, 3)
    Re = np.zeros((N, N)); iu = np.triu_indices(N); Re[iu] = take(len(iu[0])); Re = Re+Re.T-np.diag(np.diag(Re))
    Lt = np.zeros((N, N)); Lt[np.tril_indices(N)] = take(len(iu[0]))
    amp = 10**(-np.abs(take(1)[0]))
    Im = amp*Lt@Lt.T+1e-13*np.eye(N)
    Sig = v2*np.eye(N)+Re+1j*Im             # poles near v2 for parameter values near 0
    # quadrature: N=1 direct; N=2 tensor with adapted inner grid
    if N == 1:
        v, wv = quad_v([Sig[0, 0].real], [Sig[0, 0].imag]); VZ = v[:, None]; WZ = wv
    else:
        v1, w1 = quad_v([Sig[0, 0].real], [Sig[0, 0].imag+abs(Sig[0, 1])**2])
        idx = rng_fixed.choice(len(v1), size=60, p=w1/w1.sum())
        VZ, WZ = [], []
        for i in idx:
            z2 = Sig[1, 1]+Sig[0, 1]**2/(v1[i]-Sig[0, 0])
            vv, ww2 = quad_v([z2.real], [z2.imag]); VZ.append(np.column_stack([np.full(len(vv), v1[i]), vv])); WZ.append(ww2/60)
        VZ = np.vstack(VZ); WZ = np.concatenate(WZ)
    WZ = WZ/WZ.sum()
    n = len(VZ)
    LZ = np.zeros((n, N, N), complex); LZ[:] = -Sig
    for i in range(N): LZ[:, i, i] += VZ[:, i]
    LB = np.linalg.solve(LZ, np.broadcast_to(B, (n, N, C)).astype(complex))      # L_Z^{-1} B
    Xi = np.einsum('ia,nib->nab', B, LB)
    nX = np.linalg.norm(Xi, axis=(1, 2))
    M0 = np.zeros((N, N), complex); M1 = M0.copy(); M2 = M0.copy()
    for m in range(len(PH)):
        X = Mphi[m]-Xi; X[:, 0, 0] -= 1j*sigma
        x0 = np.linalg.solve(X, np.broadcast_to(np.eye(C)[:, :1], (n, C, 1)).astype(complex))[:, :, 0]
        q = 1/x0[:, 0]
        t = np.einsum('nib,nb->ni', LB, x0)
        W1 = WZ[:, None]*t.conj()
        M0 += W1.T@t
        ev = nX >= S
        M1 += W1[ev].T@t[ev]
        xi = cc[m]-1j*sigma; zeta = xi-q
        Zsig = (calA(np.conj(xi)).imag/np.pi)
        mu = np.where(zeta.imag > 0, np.abs(-q/(np.pi*Zsig)*(calA(np.where(zeta.imag > 0, zeta, 1j))-calA(np.conj(xi)))/(zeta-np.conj(xi))), 0)
        M2 += (W1*mu[:, None]).T@t
    sc = np.sqrt(np.abs(np.diag(M0))); 
    M0 = M0/sc[:, None]/sc; M1 = M1/sc[:, None]/sc; M2 = M2/sc[:, None]/sc
    M0 = M0+1e-12*np.eye(N)
    r1 = sl.eigh((M1+M1.conj().T)/2, (M0+M0.conj().T)/2, eigvals_only=True)[-1]
    r2 = sl.eigh((M2+M2.conj().T)/2, (M0+M0.conj().T)/2, eigvals_only=True)[-1]
    return r1, r2

if __name__ == '__main__':
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    nstart = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    c0 = 0.02
    for sigma in (1e-3, 1e-5, 1e-7):
        S0 = c0*sigma
        eps = np.sqrt(S0*w/3)        # |Xi_base| <= |B|^2/w <= S0
        best1 = best2 = 0
        npar = 3*N+N*(N+1)+1
        for s in range(nstart):
            rng_fixed = np.random.default_rng(5)
            x0 = rng.normal(size=npar); x0[3*N:3*N+N*(N+1)//2] *= 10**rng.uniform(-3, -0.5); x0[-1] = rng.uniform(0, 12)
            for which in (0, 1):
                def obj(x):
                    global rng_fixed
                    rng_fixed = np.random.default_rng(5)
                    try: r = evaluate(x, N, sigma, eps, np.sqrt(sigma))
                    except Exception: return 0.
                    return -r[which]
                r = minimize(obj, x0, method='Nelder-Mead', options=dict(maxfev=60 if N == 1 else 40))
                if which == 0: best1 = max(best1, -r.fun)
                else: best2 = max(best2, -r.fun)
        print('N', N, 'sigma', sigma, 'sup r1 = %.4f' % best1, ' r1/(sigma/S)^(1/6) = %.3f' % (best1/sigma**(1/12)), ' sup r2 = %.4f' % best2, flush=True)
