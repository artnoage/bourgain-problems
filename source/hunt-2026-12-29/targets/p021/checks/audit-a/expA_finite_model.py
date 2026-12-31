"""Finite model of the claim (1.3)/(1.4) of Lemma 1.1: the circle is replaced by Z_N, S~ : L^2(lambda) -> L^2(m) is ANY operator
of norm <= C (no analyticity is used at this place of the proof).  Everything is computed by full enumeration of
omega = (alpha_s, n_s)_s for each beta; compared with the bounds in the text:
   offdiag second moment <= C^2/L,   variance of the diagonal <= C^2/L,   |mean - c_beta| <= C*delta_Phi,  |c_beta| <= C.
"""
import itertools, numpy as np
rng = np.random.default_rng(1)

def run(N, L, k, Q, Phi, lam_kind, S_kind, C=1.0):
    pts = np.arange(N)
    assert N % L == 0
    arc = pts // (N // L)                       # arc index of a point
    z = np.exp(2j*np.pi*pts/N)
    if lam_kind == 'point':                     # singular measure (one atom)
        lam = np.zeros(N); lam[rng.integers(N)] = 1.0
    elif lam_kind == 'few':
        lam = np.zeros(N); idx = rng.choice(N, 3, replace=False); lam[idx] = rng.dirichlet(np.ones(3))
    else:
        lam = rng.dirichlet(np.ones(N)*0.3)
    m = np.ones(N)/N
    # operator as a matrix A acting on functions: (S~ f)(t) = sum_x A[t,x] f(x);  norm L^2(lam)->L^2(m)
    if S_kind == 'random':
        B = rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N))
    elif S_kind == 'rank1':
        B = np.outer(rng.normal(size=N)+1j*rng.normal(size=N), rng.normal(size=N)+1j*rng.normal(size=N))
    elif S_kind == 'id':                        # "identity" L^2(m) -> L^2(m)
        lam = m.copy(); B = np.eye(N, dtype=complex)
    B = B/np.linalg.norm(B, 2)*C                # operator norm C between l^2 spaces
    # l^2 -> L^2: f in L^2(lam) corresponds to sqrt(lam) f in l^2; output g = g~/sqrt(m)
    A = (B*np.sqrt(lam)[None, :])/np.sqrt(m)[:, None]
    roots = np.exp(2j*np.pi*np.arange(Q)/Q)
    worst = dict(off=0, var=0, mean=0, c=0, tot=0, g=0)
    delta_phi = 0
    for j in range(1, 2*k+1):
        P1 = [j*n for n in Phi]
        delta_phi = max(delta_phi, len(set(P1) ^ set(Phi))/len(Phi))
    g = rng.normal(size=N)+1j*rng.normal(size=N); g /= np.abs(g).max()
    for beta in range(0, N, max(1, N//4)):
        rot = (pts+beta) % N
        def w(s, n):                            # w_{s,n}(zeta) = 1_{I_s}(beta zeta)(beta zeta)^n
            return (arc[rot] == s)*np.exp(2j*np.pi*((rot*n) % N)/N)
        W = {(s, j*n): w(s, j*n) for s in range(L) for n in Phi for j in range(1, 2*k+1)}
        SW = {key: A@val for key, val in W.items()}
        ip = lambda f, h: np.vdot(h, f)/N       # (f,h) = int f conj(h) dm
        d = {(s, n): ip(SW[(s, n)], W[(s, n)]) for (s, n) in W}
        c_beta = sum(np.mean([d[(s, n)] for n in Phi]) for s in range(L))
        worst['c'] = max(worst['c'], abs(c_beta)/C)
        for j in range(1, 2*k+1):
            for l in range(1, 2*k+1):
                # full enumeration
                acc = 0.0; accg = 0.0; diagvals = []
                cnt = 0
                offsecond = 0.0
                for ns in itertools.product(Phi, repeat=L):
                    b = np.array([[ip(SW[(s, j*ns[s])], W[(t, l*ns[t])]) for t in range(L)] for s in range(L)])
                    al = np.array(list(itertools.product(roots, repeat=L)))      # all alpha
                    aj = al**j; alb = np.conj(al)**l
                    vals = np.einsum('as,st,at->a', aj, b, alb)
                    if j == l:
                        dg = np.trace(b); diagvals.append(dg)
                        off = vals-dg
                    else:
                        off = vals
                    offsecond += np.mean(np.abs(off)**2)
                    acc += np.mean(np.abs(vals-(c_beta if j == l else 0))**2)
                    if j == 1:
                        gv = np.array([ip(g, W[(t, l*ns[t])]) for t in range(L)])
                        accg += np.mean(np.abs(alb@gv)**2)
                    cnt += 1
                worst['off'] = max(worst['off'], offsecond/cnt*L/C**2)
                worst['tot'] = max(worst['tot'], np.sqrt(acc/cnt))
                if j == 1:
                    worst['g'] = max(worst['g'], accg/cnt*L)
                if j == l:
                    dv = np.array(diagvals)
                    worst['var'] = max(worst['var'], np.mean(np.abs(dv-dv.mean())**2)*L/C**2)
                    worst['mean'] = max(worst['mean'], abs(dv.mean()-c_beta)/C)
    bound_tot = C/np.sqrt(L)+C/np.sqrt(L)+delta_phi*C
    return worst, delta_phi, bound_tot

print('ratios off*L/C^2, var*L/C^2, |c|/C must be <= 1; mean <= delta_Phi; tot <= bound')
bad = 0
for lam_kind in ('point', 'few', 'dirichlet'):
    for S_kind in ('random', 'rank1', 'id'):
        for (N, L, k, Q, Phi) in ((24, 3, 1, 5, (5, 10, 20)), (24, 2, 1, 5, (5, 10, 20, 40)), (20, 2, 2, 9, (7, 14, 21, 28, 42, 84))):
            w, dp, bt = run(N, L, k, Q, Phi, lam_kind, S_kind)
            ok = w['off'] <= 1+1e-9 and w['var'] <= 1+1e-9 and w['c'] <= 1+1e-9 and w['mean'] <= dp+1e-9 and w['tot'] <= bt+1e-9 and w['g'] <= 1+1e-9
            bad += (not ok)
            print(lam_kind, S_kind, (N, L, k, Q), {a: round(float(b), 4) for a, b in w.items()}, 'delta_Phi=%.3f bound_tot=%.3f' % (dp, bt), 'OK' if ok else 'VIOLATION')
print('violations:', bad)

# What happens if Q > 4k is dropped?  Q = j+l makes the characters alpha_s^j conj(alpha_t)^l and alpha_t^j conj(alpha_s)^l coincide
k, L = 1, 2
for Q in (4, 5):
    roots = np.exp(2j*np.pi*np.arange(Q)/Q)
    al = np.array(list(itertools.product(roots, repeat=L)))
    b = np.array([[0, 1], [1, 0]], dtype=complex)
    v = np.einsum('as,st,at->a', al**2, b, np.conj(al)**2)
    print('Q=%d: E|sum|^2 = %.3f against sum|b|^2 = 2' % (Q, np.mean(np.abs(v)**2)))
