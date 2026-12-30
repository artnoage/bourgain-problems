# Sections 5.5, 5.6: high precision simulation of the passage from cut to cut (Bernoulli law).
# For a combination k with centres <= y0 we compute lambda_i^(j), psi^(j)(z_j), F_j, X_j and test (i), (iii), (iv), (v), Lemma 5 (a)(b)(c),
# and |F_{j+1} - X_j| <= 8 m gamma^-3 omega_j^2.
import numpy as np, mpmath as mp, random, math, sys
mp.mp.dps = 420
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)

def recur(e, V):
    """P_n(e)=det(e-H_n), derivative; returns lists of P_0..P_n and P'_0..P'_n (scaled exactly, mp)"""
    P = [mp.mpf(1), e-V[0]]; D = [mp.mpf(0), mp.mpf(1)]
    for v in V[1:]:
        D.append(P[-1]+(e-v)*D[-1]-D[-2])
        P.append((e-v)*P[-1]-P[-2])
    return P, D

def refine(e0, V):
    e = mp.mpf(float(e0))
    for it in range(60):
        P, D = recur(e, V)
        de = P[-1]/D[-1]
        e -= de
        if abs(de) < mp.mpf(10)**(-400): break
    return e

def spectrum(V):
    n = len(V)
    H = np.diag(np.array(V, float))+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)
    ev, U = np.linalg.eigh(H)
    return ev, U

def eigvec(e, V):
    """normalised eigenvector by two-sided recursion (stable): left solution and right solution matched at the maximum"""
    n = len(V)
    L = [mp.mpf(1)]; prev = mp.mpf(0)
    for x in range(n-1):
        nxt = (e-V[x])*L[-1]-prev
        prev = L[-1]; L.append(nxt)
    R = [mp.mpf(1)]; prev = mp.mpf(0)
    for x in range(n-1, 0, -1):
        nxt = (e-V[x])*R[-1]-prev
        prev = R[-1]; R.append(nxt)
    R.reverse()
    # match at site where |L||R| is maximal
    m = max(range(n), key=lambda i: abs(L[i]*R[i]))
    f = [L[i]/L[m] if i <= m else R[i]/R[m] for i in range(n)]
    s = mp.sqrt(sum(a*a for a in f))
    return [a/s for a in f]

def run(letters, left, G, J, tail, K=3):
    n = left+(J+1)*G+tail
    V = [rnd.choice(letters) for _ in range(n)]
    # sites 0..n-1;  y0 is the rightmost centre used
    ev, U = spectrum(V)
    cen = np.abs(U).argmax(0)
    cand = [i for i in range(n) if abs(cen[i]-left) <= 25]
    if len(cand) < K: return None
    idx = rnd.sample(cand, K)
    y0 = max(cen[i] for i in idx)
    k = [rnd.choice([-2, -1, 1, 2]) for _ in idx]
    m = sum(abs(a) for a in k)
    gaps = [np.diff(ev).min()]
    Efull = [refine(ev[i], V) for i in idx]
    Finf = sum(a*e for a, e in zip(k, Efull))
    z = [None]+[y0+j*G for j in range(1, J+2)]
    lam = {}; psi = {}
    for j in range(1, J+2):
        VV = V[:z[j]+1]
        evj, Uj = spectrum(VV)
        gaps.append(np.diff(evj).min())
        for s in range(K):
            l = int(np.abs(evj-float(Efull[s])).argmin())
            lam[j, s] = refine(evj[l], VV)
            psi[j, s] = eigvec(lam[j, s], VV)
    gam = mp.mpf(min(gaps))
    F = {j: sum(k[s]*lam[j, s] for s in range(K)) for j in range(1, J+2)}
    om = {j: max(psi[j, s][-1]**2 for s in range(K)) for j in range(1, J+2)}
    out = []
    B = max(1, max(abs(a) for a in letters)); M0 = 2*B+4
    for j in range(1, J+2):
        r = dict(j=j)
        r['(i) max|lam-E|'] = max(abs(lam[j, s]-Efull[s]) for s in range(K))
        r['(iv) ok'] = bool(om[j] >= mp.mpf(1)/(4*n)*mp.mpf(M0)**(-2*(z[j]-y0)))
        r['(v) ok'] = bool(abs(F[j]-Finf) <= 2*m/gam*om[j])
        r['omega_j'] = om[j]
        if j <= J:
            r['omega_{j+1}/omega_j'] = om[j+1]/om[j]
            X = F[j]
            worst_b = mp.mpf(0); worst_c = mp.mpf(0)
            for s in range(K):
                e = lam[j, s]; VV = V[:z[j]+1]
                # g = sum psi_l(z)^2/(l-e) = regular part of  -G(z,z;zeta) at zeta=e, G=P_{n-1}/P_n:
                # P_{n-1}(zeta)/P_n(zeta) = psi^2/(zeta-e) + sum_l' psi_l'^2/(zeta-l') -> g = - finite part
                h = mp.mpf(10)**(-140)
                def reg(zeta):
                    P, D = recur(zeta, VV)
                    return P[-2]/P[-1]-psi[j, s][-1]**2/(zeta-e)
                g = -(reg(e+h)+reg(e-h))/2
                # u+, u0 from the block (z_j+1 .. z_{j+1})
                a, b = mp.mpf(0), mp.mpf(1)      # phi(end+1), phi(end)
                for x in range(z[j+1], z[j], -1):
                    a, b = b, (e-V[x])*b-a
                up, u0 = a, b
                mm = up/(u0+g*up)
                X += k[s]*psi[j, s][-1]**2*mm
                err = abs(lam[j+1, s]-e-psi[j, s][-1]**2*mm)/(8/gam**3*psi[j, s][-1]**4)
                worst_b = max(worst_b, err)
                worst_c = max(worst_c, abs(psi[j+1, s][z[j]])/(3/gam*abs(psi[j, s][-1])))
            r['Lemma5(b) err/bound'] = worst_b
            r['Lemma5(c) ratio'] = worst_c
            r['|F_{j+1}-X_j| / (8m gam^-3 om_j^2)'] = abs(F[j+1]-X)/(8*m/gam**3*om[j]**2)
            r['|X_j-F_inf|/omega_{j+1}'] = abs(X-Finf)/om[j+1]
            r['|X_j - F_inf| / omega_j'] = abs(X-Finf)/om[j]
        out.append(r)
    return dict(n=n, y0=int(y0), centres=[int(cen[i]) for i in idx], k=k, gamma=float(gam)), out

for letters, left, G, J in [((2, -2), 60, 60, 3), ((0, 3), 60, 60, 3), ((1, -1), 80, 100, 2), ((3, -3), 40, 40, 4)]:
    for rep in range(3):
        res = run(letters, left, G, J, 80)
        if res is None: continue
        head, rows = res
        print(letters, head)
        for r in rows:
            print('   ', '; '.join('%s=%s' % (a, mp.nstr(b, 3) if isinstance(b, mp.mpf) else b) for a, b in r.items()))
