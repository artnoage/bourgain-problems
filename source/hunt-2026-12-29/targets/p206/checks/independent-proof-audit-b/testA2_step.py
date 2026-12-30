# Referee test A: literal implementation of 6.5-6.9 (faces, labels, waves, harmonics) on X^+ = T x T^M, N = K = 5.
# Points p are arbitrary real points; everything is evaluated on demand.  Not based on the author's programs.
import numpy as np, itertools, sys
rng = np.random.default_rng(7)
K = N = 5
M = int(sys.argv[1]) if len(sys.argv) > 1 else 1
DIM = 1 + M
e = lambda x: np.exp(2j*np.pi*x)
H_CUT = 0.02; XI = 6.0; C1 = 0.03
CELLS = N*20000            # cells per coordinate (multiple of N)

# a phase with values that vary on H-orbits, Lipschitz but not special
fr = rng.integers(-3, 4, size=(6, DIM)); am = rng.uniform(.3, .9, 6); ph = rng.uniform(0, 1, 6)
def Psi(p):
    p = np.asarray(p, float)
    return 2*np.pi*p[..., 0] + sum(a*np.sin(2*np.pi*(p@f + b)) for a, f, b in zip(am, fr, ph))

def pattern(kind):
    al = -np.ones(K, int)
    if kind[0] == 'tan': al = -al; al[0] = -1; return al
    al[1] = 1
    if kind[0] == 'q': al[1+kind[1]] = 1
    return al
KINDS = [('cot',), ('tan',)] + [('q', q, s) for q in range(1, (K-1)//2+1) for s in (1, -1)]
T1 = lambda x: np.clip(2-np.abs(x), 0, 1)
T2 = lambda x: np.clip(x-1, 0, 1)
def mode0(om, kind):
    """a_0 (without e(t)), kappa, W for phases om[...,K]"""
    if kind[0] == 'tan':
        z = np.tan(om); return 1+1j*z[..., 0], z.mean(-1), np.prod(T1(z/XI), -1)
    x = 1/np.tan(om)
    if kind[0] == 'cot': return 1j*(x[..., 0]+1j), x.mean(-1), np.prod(T1(x/XI), -1)
    q, s = kind[1], kind[2]
    Cq = (x*e(-q*np.arange(K)/K)).mean(-1); g = np.angle(Cq)
    return 1j*(x[..., 0]+1j)*(1-s*np.exp(1j*g))/2**.5, x.mean(-1)-s*np.abs(Cq), T2(np.abs(Cq))*np.prod(T1(x/XI), -1)
def line(p, v):               # points p + j(1,v)/K
    return np.asarray(p)[..., None, :] + np.arange(K)[:, None]*np.r_[1, v]/K
def weight(p, kind, v):
    a, kap, W = mode0(Psi(line(p, v)), kind); return W*np.clip(1-np.abs(kap)/H_CUT, 0, 1)/H_CUT
def good_at(p, vp):
    om = Psi(line(p, vp)); s = np.sin(om)
    Th = np.cos(om[..., 0]) + s[..., 0]*(1/np.tan(om[..., 1:])).sum(-1)
    return (np.abs(s[..., 1:]).min(-1) >= 2*C1) & (np.abs(Th) >= 2*C1)
def good_line(p, v, vp): return good_at(line(p, v), vp).all(-1)

def faces(p):
    """for every k the face with |I(F)|=k and chi_F(p)>0: returns list of (chi, p_F)"""
    s = p*CELLS; near = np.round(s); dist = np.abs(s-near); de = 1-2*dist
    order = np.argsort(-de); out = []
    dd = np.r_[1, de[order], 0]
    for k in range(DIM+1):
        chi = dd[k]-dd[k+1]
        c = np.floor(s)+.5
        c[order[:k]] = near[order[:k]]
        out.append((chi, c/CELLS))
    chis = np.array([x[0] for x in out]); nrm = np.sqrt((chis**2).sum())
    assert abs(chis.sum()-1) < 1e-12
    return [(c/nrm, pf) for c, pf in out]

vs = list(itertools.product(range(K), repeat=M))
labels = [(kd, v, vp) for kd in KINDS for v in vs for vp in vs]
if len(labels) > 1500: labels = [labels[i] for i in rng.choice(len(labels), 1500, replace=False)]

def carriers(I):              # Lemma 1.1, literally
    ks = []; L = set(); k = 0
    for _ in range(I):
        k += 1
        while True:
            new = {k, 2*k} | {k-a for a in ks} | {k+a for a in ks}
            if not (new & L) and len(new) == 2+2*len(ks): break
            k += 1
        L |= new; ks.append(k)
    return ks

def amp(p, delta, act):
    """dict (k,lab) -> A(p), using c_lab(p_F)"""
    res = {}
    fs = faces(np.asarray(p, float) % 1.0)
    for k, (chi, pf) in enumerate(fs):
        if chi <= 0: continue
        for i in act:
            kd, v, vp = labels[i]
            w = weight(pf, kd, v)
            if w == 0 or not good_line(pf, v, vp): continue
            a = mode0(Psi(line(p, v)), kd)[0]
            if kd[0] != 'tan': a = a*e(p[0])
            res[(k, i)] = chi*np.sqrt(delta*w)*a
    return res
def Sk(al): return [sum(al[c]*e(-c*j/K) for c in range(K))/K for j in range(K)]
SK = {kd: Sk(pattern(kd)) for kd in KINDS}

def run(p, delta):
    p = np.asarray(p, float); u = np.exp(1j*Psi(p))
    # active labels at p, at p + jV and p + jV'
    allact = range(len(labels))
    A0 = amp(p, delta, allact)
    # A^#(p) = conj(sum_j k(j) A(p+jV))
    def sharp(p, delta, idx):
        k, i = idx; kd, v, vp = labels[i]; s = 0
        for j in range(K):
            q = p + j*np.r_[1, v]/K
            s += SK[kd][j]*amp(q, delta, [i]).get(idx, 0)
        return np.conj(s)
    ids = sorted(A0)
    As = {i: sharp(p, delta, i) for i in ids}
    # labels that vanish at p must have A^#(p) = 0: check on a sample
    miss = 0
    for i in rng.choice(len(labels), 25):
        for k in range(DIM+1):
            if (k, int(i)) not in A0: miss = max(miss, abs(sharp(p, delta, (k, int(i)))))
    rmax = max([abs(np.conj(u)*A0[i]+u*np.conj(As[i])) for i in ids] or [0])
    # harmonics: all pairs of indices that are active at some point p + jV'_lab need D_r(p)
    # collect all indices active on the lines through p in direction V'_lab
    ind_all = sorted({(k, i) for i in allact for k in range(DIM+1)})
    # for each label lab: indices active at p+jV'_lab
    cache = {}
    def data(q):
        key = tuple(np.round(q % 1.0, 12))
        if key not in cache:
            a = amp(q, delta, allact); b = {i: sharp(q, delta, i) for i in a}; cache[key] = (a, b)
        return cache[key]
    by_vp = {}
    for i, (kd, v, vp) in enumerate(labels): by_vp.setdefault(vp, []).append(i)
    D = {}
    order = {x: n for n, x in enumerate(ind_all)}
    for vp, labs in by_vp.items():
        pts = [p + j*np.r_[1, vp]/K for j in range(K)]
        dat = [data(q) for q in pts]
        act = sorted({i for a, b in dat for i in a})
        om = Psi(np.array(pts)); s = np.sin(om)
        for big in act:
            if big[1] not in labs: continue
            for small in act:
                if order[small] > order[big]: continue
                for typ in ((2,) if small == big else (-1, 1)):
                    R = []
                    for a, b in dat:
                        Ai, Bi, Aj, Bj = a.get(big, 0), b.get(big, 0), a.get(small, 0), b.get(small, 0)
                        R.append(Ai*np.conj(Bi) if typ == 2 else (Ai*np.conj(Aj)+np.conj(Bi)*Bj if typ == -1 else Ai*np.conj(Bj)+np.conj(Bi)*Aj))
                    R = np.array(R)
                    if np.abs(R).max() == 0: continue
                    # solve the K x K real-linear? (complex linear) system  conj(u_j)D_j + u_j (S_alpha D)_j = -R_j
                    al = pattern(('cot',)); kk = Sk(al)
                    mat = np.array([[np.exp(-1j*om[j])*(j == l) + np.exp(1j*om[j])*kk[(l-j) % K] for l in range(K)] for j in range(K)])
                    sol = np.linalg.solve(mat, -R)
                    Dsharp = np.conj(sum(kk[j]*sol[j] for j in range(K)))
                    D[(big, small, typ)] = (sol[0], Dsharp, R[0])
    freq_idx = sorted({i for i in A0} | {x for t in D for x in t[:2]}, key=lambda x: order[x])
    ks = dict(zip(freq_idx, carriers(len(freq_idx))))
    th = rng.uniform(0, 1, 400); Z = 0*th+0j; Z2 = 0*th+0j
    for i in ids: Z = Z + A0[i]*e(ks[i]*th) + As[i]*e(-ks[i]*th)
    for (b, s_, typ), (d, ds, R) in D.items():
        r = 2*ks[b] if typ == 2 else ks[b]+typ*ks[s_]
        Z2 = Z2 + d*e(r*th) + ds*e(-r*th)
    en = sum(2*abs(A0[i])**2 for i in ids)
    exact = sum(c**2*2*sum(delta*weight(pf, *labels[i][:2])*good_line(pf, labels[i][1], labels[i][2])*abs(mode0(Psi(line(pf, labels[i][1])), labels[i][0])[0])**2 for i in allact if weight(pf, *labels[i][:2]) > 0) for c, pf in faces(p % 1.0))
    fo = 2*(np.conj(u)*Z).real
    enx = sum(abs(A0[i])**2+abs(As[i])**2 for i in ids)
    err1 = np.abs(np.abs(u+Z)**2-1-fo-enx).max(); err2 = np.abs(np.abs(u+Z+Z2)**2-1-fo-enx).max()
    print('   first order term max %.3g  bound 8h*sum|A| %.3g   energy asym %.3g  ratio err2/en^1.5 %.3g'%(abs(fo).max(), 8*H_CUT*sum(abs(A0[i]) for i in ids), abs(enx-en), err2/en**1.5))
    return len(ids), len(D), en, abs(en-exact), miss, rmax, max([abs(a) for a in A0.values()] or [0]), err1, err2, np.abs(Z).max(), np.abs(Z2).max()

if __name__ == '__main__':
    print('active  #D   energy    |en-face avg|  A#=0 test  max|res|  max|A|   err(no Z2)  err(Z2)  |Z|   |Z2|')
    pts = []
    while len(pts) < 6:
        p = rng.uniform(0, 1, DIM)
        if amp(p, 1.0, range(len(labels))): pts.append(p)
    for p in pts:
        for d in (1e-6, 1e-8):
            print(' '.join('%10.3g' % x for x in run(p, d)))
