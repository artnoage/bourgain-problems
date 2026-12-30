# Referee test C: the numbers of Section 7 (K = N = 5, Lambda_0 = 14), high precision where cheap.
import mpmath as mp, numpy as np
mp.mp.dps = 30
print('min M_eta over |eta|<=1/20: exact lower bound (1-1/2-1/20)/(2pi) =', mp.nstr((1-mp.mpf(1)/2-mp.mpf(1)/20)/(2*mp.pi), 10), ' 1/14 =', mp.nstr(mp.mpf(1)/14, 10))
print('max M_eta: (1+1/2+1/20)/(2pi) =', mp.nstr(mp.mpf('1.55')/(2*mp.pi), 10), '<= 1/4')
# true minimum for eta = +-1/20 (is Lambda_0=14 also enough numerically?)
for eta in (mp.mpf(1)/20, -mp.mpf(1)/20):
    M = lambda p: (1+mp.cos(3*p)/2+eta*mp.cos(p))/(2*mp.pi)
    g = [M(2*mp.pi*k/20000) for k in range(20000)]
    print('eta', mp.nstr(eta, 4), 'min', mp.nstr(min(g), 8), 'max', mp.nstr(max(g), 8))
    I = mp.quad(lambda p: mp.sin(p)*mp.sin(2*p)*M(p), mp.linspace(0, 2*mp.pi, 9))
    print('   int sin sin2 dM =', mp.nstr(I, 12), ' -1/8+eta/4 =', mp.nstr(-mp.mpf(1)/8+eta/4, 12), ' <= -1/9 =', mp.nstr(-mp.mpf(1)/9, 8), I <= -mp.mpf(1)/9)
    print('   int e^{i psi} dM =', mp.nstr(mp.quad(lambda p: mp.cos(p)*M(p), mp.linspace(0, 2*mp.pi, 9)), 12), ' eta/2;  int e^{3i psi} dM =', mp.nstr(mp.quad(lambda p: mp.cos(3*p)*M(p), mp.linspace(0, 2*mp.pi, 9)), 12))
    print('   Lipschitz constant of M:', mp.nstr(max(abs((-3*mp.sin(3*p)/2-eta*mp.sin(p))/(2*mp.pi)) for p in [2*mp.pi*k/2000 for k in range(2000)]), 6), '<= 196')
# |eta| that is still allowed by (D3): -1/8+eta/4 <= -1/9  <=>  eta <= 1/18
print('(D3) needs eta <= 1/18 =', float(1/18), ' and 1/20 =', .05)
k = lambda t: (2*mp.pi)**(-mp.mpf(1)/2)/(1-t*t)*mp.exp(-mp.atanh(t)**2/2)
gm = mp.findroot(lambda g: 2*mp.tanh(g)-g, 1.9)
print('max k =', mp.nstr(k(mp.tanh(gm)), 10), ' at g =', mp.nstr(gm, 8), ';  k(3/4) =', mp.nstr(k(mp.mpf(3)/4), 8), ' k(0) =', mp.nstr(k(mp.mpf(0)), 8), ' min over [0,3/4] =', mp.nstr(min(k(mp.mpf(j)/1000*mp.mpf('0.75')) for j in range(1001)), 8))
kp = max(abs(mp.diff(k, mp.mpf(j)/400)) for j in range(1, 400)); print('max |k\'| ~', mp.nstr(kp, 6))
# sum_{n != 0} (2 pi n)^{-2} = 1/12
print('sum (2 pi n)^-2 =', mp.nstr(2*mp.nsum(lambda n: 1/(2*mp.pi*n)**2, [1, mp.inf]), 12))

# profile G_0 for small cutoffs: Monte Carlo over xi_j = cot(uniform), test evenness/period/type symmetry; closed forms for Xi -> infinity
rng = np.random.default_rng(5)
K = 5
def profile(psi, XI, h, n=4000000, eta=0.0, law='uniform'):
    j = np.arange(K); out = {}
    if law == 'uniform': om = rng.uniform(0, 2*np.pi, (n, K))
    else:
        om = np.empty((0,)); 
        while om.size < n*K:
            c = rng.uniform(0, 2*np.pi, 2*n*K); acc = rng.uniform(0, 1.55, c.size) < 1+.5*np.cos(3*c)+eta*np.cos(c); om = np.r_[om, c[acc]]
        om = om[:n*K].reshape(n, K)
    om[:, 0] = psi
    x = 1/np.tan(om); z = np.tan(om)
    T1 = lambda y: np.clip(2-abs(y), 0, 1)
    W = np.prod(T1(x/XI), 1); Wt = np.prod(T1(z/XI), 1); T = lambda y: np.clip(1-abs(y), 0, None)
    C0 = x.mean(1)
    out['cot'] = (W*T(C0/h)/h*(1+x[:, 0]**2)).mean(); out['tan'] = (Wt*T(z.mean(1)/h)/h*(1+z[:, 0]**2)).mean()
    for q in (1, 2):
        Cq = (x*np.exp(-2j*np.pi*q*j/K)).mean(1); g = np.angle(Cq)
        for s in (1, -1):
            kap = C0-s*abs(Cq); out[(q, s)] = (W*np.clip(abs(Cq)-1, 0, 1)*T(kap/h)/h*(1+x[:, 0]**2)*(1-s*np.cos(g))).mean()
    return out
XI = 6.; h = .1
for psi in (0.6, 1.3):
    P1 = profile(psi, XI, h); P2 = profile(-psi, XI, h); P3 = profile(psi+np.pi, XI, h); P4 = profile(psi, XI, h, eta=.05, law='M')
    print('psi = %.1f' % psi)
    for name, P in (('psi', P1), ('-psi', P2), ('psi+pi', P3), ('psi, law M_eta eta=.05', P4)): print('   %-24s' % name, ' '.join('%s %.4f' % (k_, v) for k_, v in P.items()), ' sum/6 = %.4f' % (sum(P.values())/6))
