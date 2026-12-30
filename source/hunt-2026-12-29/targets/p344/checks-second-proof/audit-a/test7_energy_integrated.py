"""Integrated energy inequality (4.5) for sums of a few exponentials times (mixtures of) Gaussians, n=3, r=N=2.

u_j = env(x) * |enriched exponential sum|^2, frequencies with w=0, env = sum_i c_i exp(-a 4^-i |x|^2), which
behaves like (1+a|x|^2)^(-3): |grad log env| <= C a^(1/2), so (4.1) holds exactly with w_0 ~ a^(1/2)
and the data are integrable.  P_t of every term is explicit.  Integrals: log-uniform radii (Monte Carlo) in x,
trapezoidal rule in log t.  Printed:

   ratio  = ( int Phi(t1) + E(t1,t2) ) / ( int Phi(t2) + int int_B Phi D^2 dx dt/t )         -> must stay bounded
   ratio0 = the same without the B term in the denominator                                    -> may be large
   control: the same quantities for functions u_j that do NOT satisfy (4.1)
"""
import numpy as np, sys
src = open('test2_energy_pointwise.py').read().split("\n# c_1' =")[0]
exec(src)
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
I = 6; Mdec = 3


class Env:
    def __init__(self, a):
        self.al = a*4.0**(-np.arange(I)); self.c = 4.0**(-Mdec*np.arange(I))


def heat(v, env, t, x):
    """f, grad f at time t (scalar) and points x (P,3)"""
    f = 0; df = 0
    r2 = (x**2).sum(1)
    ph = 1j*TWO_PI*(x@v.dz.T)
    for al, c in zip(env.al, env.c):
        s = 1+4*al*t
        e = c*s**-1.5*np.exp((-al*r2[:, None]+ph-4*np.pi**2*t*v.d2[None, :])/s)
        fA = e@v.A
        f = f+fA.real
        df = df+((1j*TWO_PI)*((e*v.A[None, :])@v.dz)-2*al*x*fA[:, None]).real/s
    return f, df


def experiment(q, kap0, structured=True, trials=20, P=6000):
    w = q/2/(1-kap0); c1 = (1-w)/(8*w); mu = .1*(1-w)**1.5
    out = []
    for tr in range(trials):
        kap = .15*mu
        b = 10**(-rng.random()); ev = np.exp(rng.uniform(np.log(b), np.log(1/b)))
        C = np.array([1., 1.])
        if rng.random() < .5: C[rng.integers(0, 2)] = 10**(-3*rng.random())
        vp = np.array([-C[1], C[0], 0])/np.hypot(*C)
        B = ev*np.outer(vp, vp); B[2, 2] = 1
        W = [make_wave(j, C[j], B, mu, kap, rng.integers(2, 5), rng.random() < .5) for j in range(2)]
        if not structured:              # frequencies differences along e_1 for BOTH functions: (4.1) fails for u_1
            for v in W:
                n_ = np.linalg.norm(v.dz, axis=1); v.dz = np.outer(np.sign(v.dz[:, 2])*n_, np.array([1., 0, 0]))
                v.d2 = (v.dz**2).sum(1)
        dmin = min(np.sqrt(v.d2[v.d2 > 1e-30]).min() for v in W)
        dmax = max(np.sqrt(v.d2).max() for v in W)
        env = Env((dmin*10**(-rng.uniform(0, 1.5)))**2)
        w0 = np.sqrt(env.al[0])
        t1, t2 = 1e-3/dmax**2, .25/w0**2
        nt = int(np.log(t2/t1)/.35)+2
        ts = np.exp(np.linspace(np.log(t1), np.log(t2), nt)); dl = np.log(ts[1]/ts[0])
        rmin, rmax = .05/dmax, 2.0**(I+1)/w0
        r = np.exp(rng.uniform(np.log(rmin), np.log(rmax), P)); om = rng.normal(size=(P, 3)); om /= np.linalg.norm(om, axis=1)[:, None]
        x = om*r[:, None]; wt = 4*np.pi*r**3*np.log(rmax/rmin)/P
        Th = 10**rng.uniform(-3, 3)*(max(v.A.sum().real for v in W))**(2*w)
        En = np.zeros(nt); EB = np.zeros(nt); M = np.zeros(nt)
        for k, t in enumerate(ts):
            ff = [heat(v, env, t, x) for v in W]
            f = np.stack([np.maximum(a[0], 1e-300) for a in ff], 1); X = np.stack([a[1]/np.maximum(a[0], 1e-300)[:, None] for a in ff], 1)
            z = np.prod(f**w, 1); Phi = z*(1+z/Th)**(-kap0)
            D2 = t*(X**2).sum((1, 2)); D2 = np.where(Phi > 1e-14*Phi.max(), D2, 0)
            inB = np.sqrt(t)*np.abs(X[:, :, 2]).min(1) >= c1*np.sqrt(D2)
            M[k] = (Phi*wt).sum(); En[k] = (Phi*D2*wt).sum(); EB[k] = (Phi*D2*inB*wt).sum()
        tr_ = lambda y: dl*(y.sum()-.5*(y[0]+y[-1]))
        out.append(((M[0]+tr_(En))/(M[-1]+tr_(EB)), (M[0]+tr_(En))/M[-1], tr_(En)/M[0], np.log10(t2/t1)))
    o = np.array(out)
    print(f"q={q} kappa_0={kap0} w={w:.2f} {'waves (4.1)' if structured else 'CONTROL, no (4.1)'}: "
          f"max ratio {o[:,0].max():8.3f}, median {np.median(o[:,0]):6.3f}; max ratio0 {o[:,1].max():9.2f}; "
          f"max E/int Phi(t1) {o[:,2].max():7.2f}; log10(t2/t1) from {o[:,3].min():.1f} to {o[:,3].max():.1f}", flush=True)


for q, k0 in [(1.2, 0.), (1.5, 0.), (1.8, 0.), (1.5, .2)]:
    experiment(q, k0)
experiment(1.5, 0., structured=False)
experiment(1.8, 0., structured=False)
