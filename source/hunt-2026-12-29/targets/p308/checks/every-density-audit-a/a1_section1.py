# Independent check of Section 1 (own code, 60 digits): unitarity of S, formula for X, S(t), the exact
# energy difference Q_{S(t)} - Q_S = -(M_a - V_a) - 2 Re(w R), the averaged inequality of Lemma 1.1 and (1.8).
import mpmath as mp, random
mp.mp.dps = 60
random.seed(12345)
I = mp.mpc(0, 1)

def rnd(a=-1, b=1): return mp.mpf(random.uniform(a, b))

def graph(n, pr=0.4):
    A = mp.zeros(n, n)
    for i in range(n):
        for j in range(i):
            if random.random() < pr or j == i-1:
                A[i, j] = A[j, i] = 1
    return A

def system(A, v, E, ports):
    n = A.rows
    D = A.copy()
    for i in range(n): D[i, i] = v[i]-E
    for (x, s) in ports: D[x, x] -= I*s
    G = D**-1
    P = len(ports)
    S = mp.matrix(P, P)
    for a in range(P):
        for b in range(P):
            S[a, b] = (1 if a == b else 0)+2*I*mp.sqrt(ports[a][1]*ports[b][1])*G[ports[a][0], ports[b][0]]
    return D, G, S

def energy(S, f):
    P = S.rows
    return sum(abs(S[a, b])**2*(f[a]-f[b])**2 for a in range(P) for b in range(P))/2

worst = dict(unit=0, sym=0, X=0, w=0, St=0, Qdiff=0, mu=0)
viol = -mp.inf
for trial in range(12):
    n = 9
    A = graph(n)
    v = [3*rnd() for _ in range(n)]
    E = 2*rnd()
    # ports: several, some of them at the same site; port 0 = the port a at a site of its own
    sites = random.sample(range(n), 4)
    ports = [(sites[0], mp.mpf(10)**random.uniform(-6, 0.5))]+[(s, mp.mpf(10)**random.uniform(-3, 0.5)) for s in sites[1:]]
    ports.append((sites[1], mp.mpf(random.uniform(0.1, 2))))
    D, G, S = system(A, v, E, ports)
    P = len(ports)
    U = S.transpose_conj()*S
    worst['unit'] = max(worst['unit'], max(abs(U[i, j]-(i == j)) for i in range(P) for j in range(P)))
    worst['sym'] = max(worst['sym'], max(abs(S[i, j]-S[j, i]) for i in range(P) for j in range(P)))
    xa, sig = ports[0]
    g = sig*G[xa, xa]
    X = -1/g-I
    # Schur complement: E' = c - i sigma - 1/G(e,e)
    Dr = D.copy(); Dr[xa, xa] = 1
    for i in range(n):
        if i != xa: Dr[xa, i] = Dr[i, xa] = 0
    col = mp.matrix([0 if i == xa else D[i, xa] for i in range(n)])
    Ep = E+(col.T*(Dr**-1)*col)[0]
    worst['X'] = max(worst['X'], abs(X-(Ep-v[xa])/sig)/abs(X))
    assert mp.im(X) >= -mp.mpf(10)**-40
    f = [rnd(0, 1) for _ in range(P)]
    Q = energy(S, f)
    M = sum(abs(S[j, 0])**2*(f[j]-f[0])**2 for j in range(1, P))
    b = S[0, 0]
    pj = [abs(S[j, 0])**2 for j in range(P)]
    m = sum(pj[1:])
    fm = sum(pj[j]*f[j] for j in range(1, P))/m
    h = [f[j]-fm for j in range(P)]
    Va = sum(pj[j]*h[j]**2 for j in range(1, P))
    R = sum(h[j]*S[j, 0]*mp.conj(S[j, k])*h[k]*S[0, k] for j in range(1, P) for k in range(1, P))
    assert abs(R) <= Va*(1+mp.mpf(10)**-40) and Va <= M*(1+mp.mpf(10)**-40)
    def Qt(t):
        w = (X+I)*(t+I)/(2*I*(t-X))
        return -(M-Va)-2*mp.re(w*R), w
    for t in [rnd(-5, 5) for _ in range(3)]+[mp.re(X)+mp.im(X)*rnd()]:
        v2 = list(v); v2[xa] = v[xa]+sig*t
        D2, G2, S2 = system(A, v2, E, ports[1:])
        diff, w = Qt(t)
        dev = max(abs(S2[j-1, k-1]-S[j, k]-w*S[j, 0]*S[0, k]) for j in range(1, P) for k in range(1, P))
        worst['St'] = max(worst['St'], dev)
        worst['Qdiff'] = max(worst['Qdiff'], abs(energy(S2, f[1:])-Q-diff))
    # cut-off Cauchy law with Phi = indicator of [al,be]: h_Phi(z) = log((be-z)/(al-z))
    c = v[xa]
    al, be = c-mp.mpf(random.uniform(0.1, 1))*3, c+mp.mpf(random.uniform(0.1, 1))*3
    hPhi = lambda z: mp.log(be-z)-mp.log(al-z)
    N = mp.im(hPhi(c+I*sig))/mp.pi
    mu18 = (X+I)/(X-I)*(hPhi(c+sig*X)-hPhi(c+I*sig))/(2*mp.pi*I*N)
    kap = lambda t: 1/(mp.pi*N*(1+t*t))
    ta, tb = (al-c)/sig, (be-c)/sig
    pts = sorted(set([ta, tb]+[p for p in [mp.re(X)-10*mp.im(X), mp.re(X)-mp.im(X), mp.re(X), mp.re(X)+mp.im(X), mp.re(X)+10*mp.im(X), -100, -10, -1, 0, 1, 10, 100] if ta < p < tb]))
    muq = mp.quad(lambda t: (X+I)*(t+I)/(2*I*(t-X))*kap(t), pts)
    worst['mu'] = max(worst['mu'], abs(muq-mu18)/abs(mu18))
    mean = Q-(M-Va)-2*mp.re(mu18*R)
    viol = max(viol, mean-Q-2*abs(mu18)*M)
print({k: mp.nstr(v, 3) for k, v in worst.items()})
print('max of (mean of Q_S(t)) - Q_S - 2|mu|M_a (must be <= 0):', mp.nstr(viol, 5))
