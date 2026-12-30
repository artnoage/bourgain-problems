# Lemma 7: numerical test (high precision linear algebra) of the inequalities inside the proof:
# (5.6) both parts, (5.7), step (4), step (5) [existence of k, lower bound of l_T], step (6), step (7) [bound of F(Q)].
import mpmath as mp, random, math
import numpy as np
mp.mp.dps = 140
rnd = random.Random(7)

def rand_mat(q):
    return mp.matrix([[mp.mpf(rnd.gauss(0, 1)) for _ in range(q)] for _ in range(q)])

def rand_orth(q):
    Q, R = mp.qr(rand_mat(q))
    return Q

def rand_pd(q, spread, near_coord=False):
    U = rand_orth(q)
    if near_coord:
        U = mp.eye(q)+rand_mat(q)*mp.exp(-rnd.uniform(0, spread))
    D = mp.diag([mp.exp(rnd.uniform(-spread, spread)) for _ in range(q)])
    M = U*D*U.T
    return (M+M.T)/2

def eigs(Q):
    E = mp.eigsy(Q, eigvals_only=True)
    return [float(mp.log(E[i])) for i in range(Q.rows)]

def simdiag(Q, Qp):
    """W, tau, tau' with Q = W diag(tau) W^T, Q' = W diag(tau') W^T"""
    q = Q.rows
    L = mp.cholesky(Q)
    Li = L**-1
    M = Li*Qp*Li.T
    M = (M+M.T)/2
    E, U = mp.eigsy(M)
    W = L*U
    return W, [mp.mpf(1)]*q, [E[i] for i in range(q)]

def comb(W, t):
    M = W*mp.diag(t)*W.T
    return (M+M.T)/2

def nfun(s_i, s):
    s_i = np.array(s_i)[:, None]
    return (1/(1+np.exp(np.clip(s[None, :]-s_i, -700, 700)))).sum(0)

def p(y, q):
    return y*(3*q-y)/(2*q*q)

def F(s_i, q, L0):
    top = max(max(s_i), -L0)+45
    s = np.linspace(-L0, top, 200001)
    return np.trapezoid(p(nfun(s_i, s), q), s)

viol = dict(sub=0, ind=0, f57=0, st4=0, st5=0, st6=0)
margins = dict(sub=1e9, f57=1e9, st4=1e9, st5=1e9, st6=1e9)
trials = 0
for trial in range(400):
    q = rnd.choice([2, 2, 3, 3, 4, 5])
    spread = rnd.choice([1, 5, 20, 60])
    Q = rand_pd(q, spread, near_coord=rnd.random() < 0.4)
    l = rnd.choice([1.0, 2.0, 6.0])
    th = [mp.exp(rnd.uniform(-l, l)) for _ in range(q)]
    Th = mp.diag(th); Thi = mp.diag([1/t for t in th])
    Qp = Thi*Q*Thi; Qp = (Qp+Qp.T)/2
    W, t, tp = simdiag(Q, Qp)
    # consistency of the simultaneous diagonalisation
    err = mp.mnorm(comb(W, tp)-Qp, 1)/mp.mnorm(Qp, 1)
    assert err < mp.mpf(10)**(-60), err
    V = comb(W, [max(a, b) for a, b in zip(t, tp)])
    A = comb(W, [min(a, b) for a, b in zip(t, tp)])
    sQ, sQp, sV, sA = eigs(Q), eigs(Qp), eigs(V), eigs(A)
    # (5.6) first part: log det(1+e^-s Q) submodular, all s on a grid
    s = np.linspace(-2*spread-60, 2*spread+60, 4001)
    def Phi(si):
        si = np.array(si)[:, None]
        return np.logaddexp(0, si-s[None, :]).sum(0)
    d = Phi(sQ)+Phi(sQp)-Phi(sV)-Phi(sA)
    margins['sub'] = min(margins['sub'], d.min())
    if d.min() < -1e-8: viol['sub'] += 1
    # (5.6) second part: random v near the boundaries
    Qi, Qpi, Vi, Ai = Q**-1, Qp**-1, V**-1, A**-1
    for _ in range(10):
        v = rand_mat(q)[:, 0]
        c = rnd.uniform(0.3, 1.2)
        f = lambda M: (v.T*M*v)[0]
        nrm = mp.sqrt(min(f(Qi), f(Qpi)) if rnd.random() < .5 else max(f(Qi), f(Qpi)))
        v = v*(c/nrm)
        lhs = int(f(Qi) <= 1)+int(f(Qpi) <= 1)
        rhs = int(f(Vi) <= 1)+int(f(Ai) <= 2)
        if lhs > rhs: viol['ind'] += 1
    # (5.7) with c = 2 l  and L0 = depth such that Q, Q' >= e^{-L0}
    L0 = max(5.0, -min(sQ+sQp+sA)+rnd.uniform(0, 5))
    top = max(sQ+sQp+sV)+45
    g = np.linspace(-L0, top, 200001)
    nQ, nQp, nV, nA = nfun(sQ, g), nfun(sQp, g), nfun(sV, g), nfun(sA, g)
    lhs = np.trapezoid(p(nQ, q)+p(nQp, q), g)
    rhs = np.trapezoid(p(nV, q)+p(nA, q), g)+np.trapezoid((nV-nQ)**2, g)/(2*q*q)-2*l
    margins['f57'] = min(margins['f57'], lhs-rhs)
    if lhs-rhs < -1e-6: viol['f57'] += 1
    # (4)
    G = np.trapezoid((nV-nQ)**2, g)/(2*q*q)
    ell = sum(sV)-sum(sQ)
    m4 = G-(ell-4*q*q)/(50*q*q)
    margins['st4'] = min(margins['st4'], m4)
    if m4 < -1e-6: viol['st4'] += 1
    # (5) existence of k: group of q-1 or fewer matrices separating the pair (i,j) by e^-l
    i = max(range(q), key=lambda a: Q[a, a]*Qi[a, a])
    HQ = float(mp.log(Q[i, i]*Qi[i, i]))
    E, U = mp.eigsy(Q)
    R12 = U*mp.diag([mp.sqrt(E[a]) for a in range(q)])*U.T
    Rm12 = U*mp.diag([1/mp.sqrt(E[a]) for a in range(q)])*U.T
    if all(abs(th[i]-th[j]) >= mp.exp(-l) for j in range(q) if j != i):
        # one matrix separates i from all other j; then the proof gives ||Q^-1/2 Theta Q^1/2|| >= e^s with log H < 2(q-1)(s+l+1)
        M = Rm12*Th*R12
        sv = mp.svd_r(M, compute_uv=False)
        lognorm = float(mp.log(sv[0]))
        # claim (contrapositive, valid if norm >= e^l): HQ <= 2 (q-1)(max(lognorm,l)+l+1)
        m5 = 2*(q-1)*(max(lognorm, l)+l+1)-HQ
        margins['st5'] = min(margins['st5'], m5)
        if m5 < 0: viol['st5'] += 1
        # l_T >= 2 s - 2 q l
        if ell < 2*lognorm-2*q*l-1e-6: viol['st5'] += 1
    # (6): eigenvalues of Q >= min_i Q_ii / (q H)
    lower = float(mp.log(min(Q[a, a] for a in range(q))))-HQ-math.log(q)
    margins['st6'] = min(margins['st6'], min(sQ)-lower)
    if min(sQ) < lower-1e-9: viol['st6'] += 1
    trials += 1
print('trials', trials, 'violations', viol)
print('smallest margins', margins)

# (7): F of the final ellipsoid
bad = 0; mm = 1e9
for q in range(2, 9):
    for L0 in [20., 100., 1000.]:
        for hn in [0.5, 3., 10.]:
            if hn > L0: continue
            si = [hn-L0]+[hn+math.log(2*q)]*(q-1)
            val = F(si, q, L0)
            bound = (1-1/(2*q))*L0+2*hn+math.log(2*q)+2
            mm = min(mm, bound-val); bad += val > bound
print('step (7): violations', bad, 'smallest margin', mm)
