"""Random configurations l0<a1<b1<...: spectral radius of M, r >= 3 sigma^2, test vector (not part of the proof)."""
import numpy as np
rng = np.random.default_rng(1)
Mq = 400
th = (2*np.arange(1, Mq+1)-1)*np.pi/(2*Mq)
def run(e):
    N = (len(e)-1)//2
    l0 = e[0]; a = e[1::2]; b = e[2::2]
    pts = [ (a[n]+b[n])/2 + (b[n]-a[n])/2*np.cos(th) for n in range(N)]
    def rest(l, n):
        s = np.abs(l-l0)
        for j in range(N):
            if j != n: s = s*np.abs((l-a[j])*(l-b[j]))
        return np.sqrt(s)
    # chi through zeros: unknown mu_n; solve linear system in the Lagrange-type basis prod_{j!=k}(l-c_j)
    c = (a+b)/2
    P = np.zeros((N, N)); q = np.zeros(N)
    scale = np.zeros(N)
    for n in range(N):
        l = pts[n]; rr = rest(l, n)
        full = np.prod([l-c[j] for j in range(N)], axis=0)
        for k in range(N):
            P[n, k] = np.sum(np.prod([l-c[j] for j in range(N) if j != k], axis=0)/rr)
        q[n] = -np.sum(full/rr)
        s = np.abs(P[n]).max(); P[n] /= s; q[n] /= s
    al = np.linalg.solve(P, q)
    chi = lambda l: np.prod([l-c[j] for j in range(N)], axis=0) + sum(al[k]*np.prod([l-c[j] for j in range(N) if j != k], axis=0) for k in range(N))
    mu = []
    for n in range(N):
        x, y = a[n], b[n]; fx = chi(np.array([x]))[0]
        for _ in range(100):
            m = (x+y)/2; fm = chi(np.array([m]))[0]
            if fm*fx > 0: x = m
            else: y = m
        mu.append((x+y)/2)
    mu = np.array(mu)
    M = np.zeros((N, N)); m = np.zeros(N); s2 = np.zeros(N); chk = np.zeros(N)
    beta = (b[:-1]+a[1:])/2
    x = np.array([np.prod(mu[k]-beta)/np.prod([mu[k]-mu[j] for j in range(N) if j != k]) for k in range(N)])
    for n in range(N):
        l = pts[n]
        w = np.prod([np.abs(l-mu[j]) for j in range(N) if j != n], axis=0)/(2*rest(l, n)) if N > 1 else 1/(2*rest(l, n))
        m[n] = w.sum(); s2[n] = ((l-mu[n])**2*w).sum()/m[n]
        for k in range(N):
            if k != n: M[n, k] = ((l-mu[n])**2*w/((l-mu[k])*(mu[n]-mu[k]))).sum()/m[n]
        chk[n] = np.abs(np.prod([l-bb for bb in beta], axis=0) if N > 1 else 1.0/1).__mul__(1/(2*rest(l, n))).sum()/m[n]
    r = np.linalg.solve(np.eye(N)-M, 3*s2)
    rho = max(abs(np.linalg.eigvals(M)))
    err = np.max(np.abs((x-M@x)-chk)/np.abs(chk))
    return rho, (r/(3*s2)).min(), x.min(), err
worst = 0
for trial in range(4000):
    N = rng.integers(2, 7)
    lens = np.exp(rng.uniform(-6, 3, size=2*N))
    e = np.concatenate([[0.0], np.cumsum(lens)])
    rho, q, xm, err = run(e)
    if err > 1e-6:
        skipped = globals().get("skipped", 0) + 1
        continue
    worst = max(worst, rho)
    assert rho < 1 and q >= 1-1e-9 and xm > 0, (e, rho, q)
print("max spectral radius over trials", worst, " skipped", globals().get("skipped", 0))
