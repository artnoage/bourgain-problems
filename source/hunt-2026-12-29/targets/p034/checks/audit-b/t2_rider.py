"""End-to-end test of the proof of Theorem R (Section 6) in a finite model:
Omega = (Z/M)^A in place of T^A, M a multiple of the exponent of G. All statements of the proof have exact analogues.
L_0(F) = int_Omega phase(w) F(w, x(w)) dw with x(w) a maximising point of |sum c_g conj(w_g) g(x)|  -> bounded by |||.|||.
"""
import numpy as np, itertools
rng = np.random.default_rng(7)

def run(mods, A, M, ntry=3):
    G = list(itertools.product(*[range(m) for m in mods]))
    nG = len(G); idx = {x: i for i, x in enumerate(G)}
    def char(g, x): return np.exp(2j*np.pi*sum(a*b/m for a, b, m in zip(g, x, mods)))
    X = np.array([[char(g, x) for x in G] for g in G])         # X[chi, x]
    n = len(A)
    W = np.array(list(itertools.product(range(M), repeat=n)))   # omega index
    w = np.exp(2j*np.pi*W/M)
    nW = len(W); widx = {tuple(v): i for i, v in enumerate(W)}
    # action of t: w_g -> g(t) w_g ; g(t) = exp(2 pi i * sum a t/m) = exp(2 pi i * k/M)
    def shift(t): return [int(round(M*sum(a*b/m for a, b, m in zip(g, t, mods)))) % M for g in A]
    Ag = np.array([X[idx[g]] for g in A])                       # |A| x |G|
    worst = 0; worstnorm = 0; worstl2 = 0; supp = 0; worstL=0
    for _ in range(ntry):
        c = rng.random(n) + 0.05
        S = (w.conj()*c) @ Ag                                   # nW x nG  values of sum c_g conj(w_g) g(x)
        xi = np.argmax(np.abs(S), axis=1)
        val = S[np.arange(nW), xi]
        ph = np.conj(val)/np.abs(val)
        # measure phi0 on Omega x G : mass ph(w)/nW at (w, x(w))
        phi0 = np.zeros((nW, nG), complex); phi0[np.arange(nW), xi] = ph/nW
        # average over G: L(F) = mean_t L_0(F o tau_t); measure = mean_t (tau_t)_* phi0
        phi = np.zeros_like(phi0)
        for t in G:
            s = shift(t)
            neww = np.array([widx[tuple((v+s) % M)] for v in W])
            newx = np.array([idx[tuple((a+b) % m for a, b, m in zip(x, t, mods))] for x in G])
            tmp = np.zeros_like(phi0)
            tmp[np.ix_(neww, newx)] = phi0
            phi += tmp/nG
        # bound |L(F)| <= |||F||| <=> for a.e. w: nW * sum_x |phi(w,x)| <= 1
        worstL = max(worstL, (nW*np.abs(phi).sum(axis=1)).max())
        # phi_chi(m) = L(conj(w^m) chi)
        ms = np.array(list(itertools.product(range(M), repeat=n)))
        E = np.exp(-2j*np.pi*(ms @ W.T)/M)                      # ms x omega
        P = E @ phi @ X.T                                       # P[m, chi]
        worstl2 = max(worstl2, (np.abs(P)**2).sum(axis=0).max())
        # support property: phi_chi(m)=0 unless sum m_g g = chi
        for i, m in enumerate(ms):
            tot = tuple(sum(int(a)*g[k] for a, g in zip(m, A)) % mods[k] for k in range(len(mods)))
            mask = np.ones(nG, bool); mask[idx[tot]] = False
            supp = max(supp, np.abs(P[i, mask]).max() if mask.any() else 0)
        kap = np.array([P[[k for k, m in enumerate(ms) if tuple(m) == tuple(1 if j == i else 0 for j in range(n))][0], idx[g]]
                        for i, g in enumerate(A)])
        # sum c_g kappa_g = E sup
        assert abs((c*kap).sum() - np.abs(val).mean()) < 1e-9
        for tau in (0.5, 0.2, 0.05):
            b = np.exp(2j*np.pi*rng.random(n))
            def R(bb): return np.prod(1+2*tau*np.real(bb*w), axis=1)
            K = 0.5*(R(b)-1j*R(1j*b))
            assert R(b).min() > -1e-12 and abs(R(b).mean()-1) < 1e-9
            assert np.abs(K).mean() <= 1+1e-12
            # coefficients of K: k(m)
            k = (np.exp(-2j*np.pi*(ms @ W.T)/M) @ K)/nW
            for i, m in enumerate(ms):
                mm = [int(v) if v <= M//2 else int(v)-M for v in m]
                if all(abs(v) <= 1 for v in mm):
                    pred = 0.5*tau**sum(map(abs, mm))*np.prod([b[j]**mm[j] for j in range(n)])*(1-1j*1j**sum(mm))
                    assert abs(k[i]-pred) < 1e-9
                    if sum(map(abs, mm)) == 1:
                        j = [q for q in range(n) if mm[q]][0]
                        assert abs(k[i]-(tau*b[j] if mm[j] == 1 else 0)) < 1e-9
                    if sum(map(abs, mm)) >= 2: assert abs(k[i]) <= tau**2+1e-12
                else: assert abs(k[i]) < 1e-9
            lam = (k[:, None]*P**2).sum(axis=0)                 # lambda_b(chi)
            # total variation of the measure with int chi dlam = lam(chi): density = sum_chi lam(chi) conj(chi)
            dens = lam @ X.conj()/nG
            worstnorm = max(worstnorm, np.abs(dens).sum())
            for i, g in enumerate(A):
                worst = max(worst, abs(lam[idx[g]]-tau*kap[i]**2*b[i])/tau**2)
    print(mods, "A=", A, "M=", M, ": max ||nu_w||=%.6f  max sum|phi|^2=%.4f  off-support=%.1e  max ||lambda_b||=%.4f  max |lambda_b(g)-tau k^2 b|/tau^2=%.4f" %
          (worstL, worstl2, supp, worstnorm, worst))
    assert worstL <= 1+1e-9 and worstl2 <= 1+1e-9 and supp < 1e-9 and worstnorm <= 1+1e-9 and worst <= 1+1e-9

run((2,), [(1,)], 8)
run((2, 2), [(1, 0), (0, 1), (1, 1)], 6)
run((3,), [(1,), (2,)], 9)            # g and -g
run((4,), [(1,), (2,), (3,)], 8)      # contains element of order 2 and g,-g
run((5,), [(1,), (2,), (4,)], 10)
run((6,), [(1,), (3,), (5,)], 6)
run((2, 3), [(1, 0), (0, 1), (1, 2)], 6)
run((7,), [(1,), (2,), (4,)], 7)
run((2, 2, 2), [(1, 1, 0), (0, 1, 1), (1, 0, 1)], 6)
print("Section 6: all steps ok in the finite model")
