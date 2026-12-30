"""Section 9: (U), (D), graph connectivity and path step; Section 10: Lemma 10.1, (10.1), 10.3; 11.7 flux identity."""
import numpy as np
rng = np.random.default_rng(17)
# (U), (D)
wU = wD = wD0 = 0
for _ in range(200000):
    D = float(rng.choice([1, 2, 5, 30])); ze = rng.normal()*rng.choice([1, 10, 100])+1j*abs(rng.normal())*10**rng.uniform(-6, 2)
    al, be = (rng.normal()+1j*rng.normal(), rng.normal()+1j*rng.normal()); al *= 10**rng.uniform(-3, 3)
    if rng.random() < 0.3: al = 0
    Fv = lambda v: (al*v+be)/(v-ze)
    v = rng.uniform(-D, D)-1j*rng.choice([0, 1])*rng.random()
    rhsU = (2*D+3)*(1+(D+2)/abs(v-ze))*max(abs(Fv(-1j)), abs(Fv(-2j)))
    wU = max(wU, abs(Fv(v))/rhsU)
    zp = rng.uniform(-1, 1)-1j*rng.uniform(1, 2)
    if al == 0: wD0 = max(wD0, (D+4)**-2*abs(Fv(zp))/abs(Fv(v)))
    else:
        v = v.real; v0 = -be/al; eta = min(1, abs(v-v0))     # largest eta for which v is not exceptional
        wD = max(wD, eta*(D+4)**-2*abs(Fv(zp))/abs(Fv(v)))
print('(U) max lhs/rhs %.3f   (D) %.3f  alpha=0: %.3f  (all must be <=1)' % (wU, wD, wD0))

# graph of Lemma 9.1 on a cell with hostile Sigma
def cellset(ell):
    I = [(a, b) for a in range(-ell, ell+1) for b in range(-ell, ell+1)]
    S = set(I); nb = lambda s: [(s[0]+1, s[1]), (s[0]-1, s[1]), (s[0], s[1]+1), (s[0], s[1]-1)]
    Y1 = {t for s in I for t in nb(s)}-S; Y2 = {t for s in Y1 for t in nb(s)}-S-Y1
    return I, sorted(Y1), sorted(Y2), nb
allconn = True; minstep = 9
for trial in range(120):
    ell = rng.integers(2, 6); E = rng.choice([0, 1.3, 7.0, -20.])
    I, Y1, Y2, nb = cellset(ell); R = I+Y1+Y2; ix = {s: i for i, s in enumerate(R)}
    A = np.zeros((len(R),)*2)
    for s in R:
        for t in nb(s):
            if t in ix: A[ix[s], ix[t]] = 1
    i2 = [ix[s] for s in Y2]
    B = rng.normal(size=(len(i2), len(i2)))+1j*0
    Re = (B+B.T).real*rng.choice([0, 1, 100]); C = rng.normal(size=(len(i2), 3)); Im = C@C.T*rng.choice([0, 1e-3, 1, 1e4])
    Sig = np.zeros((len(R),)*2, complex); Sig[np.ix_(i2, i2)] = Re+1j*Im
    z0 = -1j*rng.choice([1, 2], len(R))
    G0 = np.linalg.inv(A+np.diag(z0-E)-Sig)
    c1 = 1/(2*(abs(E)+6)**2)
    adj = np.abs(G0) >= c1
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in np.where(adj[x])[0]:
            if y not in seen: seen.add(y); st.append(y)
    ok = all(ix[s] in seen for s in I+Y1); allconn &= ok
    # commutator identity for a random splitting
    a, a2 = I[0], (I[0][0]+1, I[0][1]); P = np.diag((rng.random(len(R)) < .5).astype(float)); P[ix[a], ix[a]] = 1; P[ix[a2], ix[a2]] = 0
    L = np.linalg.inv(G0); val = L[:, ix[a]]@(P@G0-G0@P)@L[:, ix[a2]]
    assert abs(val+1) < 1e-8, val
print('graph: I u Y1 in one component in all cases:', allconn)

# Lemma 10.1, worst case search over (a,b,e) for uniform densities on [0,1/M]... scale: ||rho||=1, uniform on [0,1]
best = 0
U = (np.arange(4000)+0.5)/4000
for _ in range(4000):
    b = 10**rng.uniform(-3, 1); a = rng.uniform(-2, 3)-1j*0; e = rng.uniform(-2, 3); s = 10**rng.uniform(0, 3)
    u = U[rng.integers(0, 4000, 300)]
    # exact in V_x for each V_y: disc |X - b^2/Y| <= b/(s|Y|)
    Y = u-e; cen = a+b*b/Y; rad = b/(s*abs(Y))
    pr = np.clip(np.minimum(cen+rad, 1)-np.maximum(cen-rad, 0), 0, 1).mean()
    best = max(best, s*pr)
print('Lemma 10.1: sup s P(|G_xy|>=s)/||rho|| over random (a,b,e): %.2f (proof: 8)' % best)

# (10.1), 10.3 and flux identity on a strip with random open sites
W = 5; Lx = 14
idx = {(a, b): a*W+b for a in range(Lx) for b in range(W)}
n = Lx*W; A = np.zeros((n, n))
for (a, b), i in idx.items():
    for t in ((a+1, b), (a, (b+1) % W)):
        if t in idx: A[i, idx[t]] = A[idx[t], i] = 1
e1 = e3 = e7 = 0
for _ in range(200):
    V = rng.standard_cauchy(n); sig = np.where(rng.random(n) < .1, 10**rng.uniform(-4, 0, n), 0); col = np.arange(n)//W
    sig[col == 6] = 0; sig[(col == 0) | (col == Lx-1)] = 0
    Lcc = A+np.diag(V-1j*sig); Lco = Lcc-1j*np.diag((col == Lx-1)*1.); Loo = Lco-1j*np.diag((col == 0)*1.)
    Gcc, Gco, Goo = map(np.linalg.inv, (Lcc, Lco, Loo))
    f, l = np.where(col == 0)[0], np.where(col == Lx-1)[0]
    Id = np.eye(W)
    e3 = max(e3, np.abs(Gco[np.ix_(f, l)]-(Id-1j*Gco[np.ix_(f, f)])@Goo[np.ix_(f, l)]).max()/np.abs(Gco[np.ix_(f, l)]).max(),
             np.abs(Gcc[np.ix_(f, l)]-Gco[np.ix_(f, l)]@(Id-1j*Gcc[np.ix_(l, l)])).max()/np.abs(Gcc[np.ix_(f, l)]).max())
    s = 6; Lft, Rgt = np.where(col < s)[0], np.where(col > s)[0]; cs = np.where(col == s)[0]
    Gl = np.linalg.inv(Loo[np.ix_(Lft, Lft)]); Gr = np.linalg.inv(Loo[np.ix_(Rgt, Rgt)])
    val = Gl[:, -W:]@Goo[np.ix_(cs, cs)]@Gr[:W, :]
    e1 = max(e1, np.abs(val-Goo[np.ix_(Lft, Rgt)]).max()/np.abs(val).max())
    # flux
    j = f[rng.integers(W)]; u = Goo[:, j]; sg = sig+(col == 0)+(col == Lx-1)
    Dset = (col <= 2) | (rng.random(n) < .4) & (col < Lx-1)
    lhs = np.sum(sg[~Dset]*abs(u[~Dset])**2)
    rhs = (u[~Dset].conj()@A[np.ix_(~Dset, Dset)]@u[Dset]).imag
    e7 = max(e7, abs(lhs-rhs)/max(lhs, 1e-300) if lhs > 1e-12 else 0)
    assert abs(np.sum(sg*abs(u)**2)-u[j].imag) < 1e-9 and u[j].imag <= 1+1e-12
print('(10.1) %.1e  10.3 %.1e  flux %.1e' % (e1, e3, e7))
