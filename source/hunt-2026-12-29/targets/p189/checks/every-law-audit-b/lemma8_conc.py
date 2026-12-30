# "Attack" on Lemma 8: for fixed energies lambda_i and numbers g_i choose beta and L adversarially:
#   (1) hyperplanes through q random sample points (m_1,...,m_q) in R^q (beta = normal vector, L = - offset);
#   (2) beta = finite difference coefficients for close energies (then the sum is of size delta^{q-1}), L = - (a sample value) or - median;
# and count the proportion of samples with |X| < eps * max|beta|.   Lemma 8 says: proportion <= 1 - c/m for eps = N^{-C m^10}.
# Double precision is not enough for (2); we use Python integers/Fractions of high precision through mpmath with vectorised numpy object arrays.
import numpy as np, mpmath as mp, math, itertools
mp.mp.dps = 60
rng = np.random.default_rng(5)

def samples(letters, lam, g, G, M):
    """array M x q of m_i = u_i^+/(u_i^0+g_i u_i^+), common potential for all energies"""
    W = rng.choice(np.array(letters), size=(M, G))
    out = np.empty((M, len(lam)), dtype=object)
    for i, la in enumerate(lam):
        # phi(G+1)=0, phi(G)=1, go down to phi(1), phi(0)
        a = np.array([mp.mpf(0)]*M, dtype=object); b = np.array([mp.mpf(1)]*M, dtype=object)
        for z in range(G-1, -1, -1):
            v = W[:, z]
            c = np.array([(la-int(v[s]))*b[s]-a[s] for s in range(M)], dtype=object)
            a, b = b, c
        # now b = phi(0), a = phi(1)
        out[:, i] = [a[s]/(b[s]+g[i]*a[s]) if b[s]+g[i]*a[s] != 0 else mp.mpf(10)**50 for s in range(M)]
    return out

def normal(P):
    """beta, L with <beta,p>+L=0 for the q rows p of P"""
    q = P.shape[0]
    A = mp.matrix(q, q)
    for a in range(q-1):
        for i in range(q): A[a, i] = P[a+1, i]-P[0, i]
    for i in range(q): A[q-1, i] = mp.mpf(float(rng.normal()))
    r = mp.matrix(q, 1); r[q-1] = 1
    try: b = mp.lu_solve(A, r)
    except ZeroDivisionError: return None
    mx = max(abs(b[i]) for i in range(q))
    b = [b[i]/mx for i in range(q)]
    return b, -sum(b[i]*P[0, i] for i in range(q))

M = 600
for letters in [(1, -1), (0, 1), (0, 3), (2, -2)]:
    for q in (1, 2, 3, 4):
        lam = sorted(mp.mpf(float(rng.uniform(-2, 2))) for _ in range(q)); g = [mp.mpf(float(rng.normal()))*rng.choice([1, 1000]) for _ in range(q)]
        S = samples(letters, lam, g, 60, M)
        res = {}
        for eps in (1e-3, 1e-6, 1e-12):
            best = 0
            for _ in range(60):
                sub = rng.choice(M, q, replace=False)
                r = normal(S[sub, :])
                if r is None: continue
                b, L = r
                X = sum(b[i]*S[:, i] for i in range(q))+L
                best = max(best, sum(1 for t in X if abs(t) < eps)/M)
            res[eps] = best
        line = 'letters %s q=%d  (1) max proportion |X|<eps: ' % (letters, q)+' '.join('eps=%g:%.3f' % (e, res[e]) for e in res)
        if q >= 2:
            de = mp.mpf(10)**-4; la0 = mp.mpf(float(rng.uniform(-2, 2)))
            lam2 = [la0+i*de for i in range(q)]; g2 = [mp.mpf(1)/3]*q
            S2 = samples(letters, lam2, g2, 60, M)
            b = [mp.mpf((-1)**i*math.comb(q-1, i)) for i in range(q)]; mx = max(abs(t) for t in b)
            X0 = sum(b[i]*S2[:, i] for i in range(q))/mx
            med = sorted(X0)[M//2]
            un = float(de**(q-1))
            line += '  (2) close energies, unit=delta^(q-1): '+' '.join('eps=%g*unit:%.3f' % (e, max(sum(1 for t in X0 if abs(t-c) < e*un)/M for c in list(X0[:60])+[med])) for e in (1e-1, 1e-3, 1e-6))
        print(line, flush=True)
