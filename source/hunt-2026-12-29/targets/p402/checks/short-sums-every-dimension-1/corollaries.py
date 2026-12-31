"""Second reader: Corollaries 3 and 4 for the group GA (d=2, delta=0.9598): X^{-delta}|sum chi(X lambda_g) lambda_g^{iT}| and X^{-delta}|sum chi(cosh d_g/X)(cosh d_g)^{iT}|,
largest value over 40 random T in [T0,2T0], for fixed X and growing T0 (kappa = log X/log T0).  Also a check of (5.3) and (5.5) on random elements."""
import numpy as np, time
from group2 import GA
G = GA; rng = np.random.default_rng(2); M = np.array(G.M); o = (0.45+0.2j, 0.8)

def full(Gm, par, a):               # matrix of g = (word)*iota_a, and its parity
    m = np.where((par == 1)[:, None, None], np.conj(M[a]), M[a]); return np.einsum('nij,njk->nik', Gm, m), 1-par
def enumerate_lambda(lmin):
    S = G.start(); out = []; par_out = []
    while len(S[0]):
        F, p = full(*S); lam = 1/abs(F[:, 1, 0])**2; k = lam >= lmin; F, p = F[k], p[k]; out.append(F); par_out.append(p)
        S = G.children(*(q[k] for q in S))
    return np.concatenate(out), np.concatenate(par_out)
def act3(F, p, z, h):               # action on H^3
    z = np.where(p == 1, np.conj(z), z); a, b, c, d = F[:, 0, 0], F[:, 0, 1], F[:, 1, 0], F[:, 1, 1]; D = abs(c*z+d)**2+abs(c)**2*h**2
    return ((a*z+b)*np.conj(c*z+d)+a*np.conj(c)*h**2)/D, h/D
def coshd(z, h, z2, h2): return (abs(z-z2)**2+h**2+h2**2)/(2*h*h2)
def bump(u):                        # smooth, support |u|<1
    return np.where(abs(u) < 1, np.exp(1-1/np.maximum(1-u*u, 1e-12)), 0)

if __name__ == '__main__':
    t = time.time(); X = 3000.0; F, p = enumerate_lambda(0.02/X); lam = 1/abs(F[:, 1, 0])**2
    pg = F[:, 0, 0]/F[:, 1, 0]; qg = -F[:, 1, 1]/F[:, 1, 0]; qg = np.where(p == 1, np.conj(qg), qg); print('elements', len(lam), 'time %.0f' % (time.time()-t))
    # (5.3), (5.5)
    i, j = rng.integers(20000, size=(2, 3000)); FF = np.einsum('nij,njk->nik', F[i], np.where((p[i] == 1)[:, None, None], np.conj(F[j]), F[j])); l = 1/abs(FF[:, 1, 0])**2
    ok = abs(pg[j]-qg[i]) > 1e-6; print('(5.3) max relative error %.1e' % abs(l[ok]/(lam[i]*lam[j]/abs(pg[j]-qg[i])**2)[ok]-1).max())
    zg, hg = act3(F[j], p[j], o[0], o[1]); z2, h2 = act3(F[i], p[i], zg, hg); D2 = abs(zg-qg[i])**2+hg**2
    print('(5.5) max relative error of the height %.1e ; | |Z_gamma-p_v| - lambda_v |Z_g-q_v|/|go-q_v|^2 | <= %.1e' % (abs(h2/(lam[i]*hg/D2)-1).max(), abs(abs(z2-pg[i])-lam[i]*abs(zg-qg[i])/D2).max()))
    zo, ho = act3(F, p, o[0], o[1]); V = coshd(o[0], o[1], zo, ho)
    A3 = bump(np.log(X*lam)/0.7); k = A3 > 0; A3, L3 = A3[k], np.log(lam[k]); A4 = bump((np.log(V/X)-1)/0.7); k = A4 > 0; A4, L4 = A4[k], np.log(V[k]); assert (np.log(V)[lam < 0.03/X] > np.log(X)+1.7).all()
    print('X=%g terms %d and %d ; X^-delta sum of |terms|: %.3f and %.3f' % (X, len(A3), len(A4), A3.sum()/X**G.delta, A4.sum()/X**G.delta))
    for T0 in (1, 10, 100, 1000, 1e4, 1e5, 1e6, 1e7):
        Ts = T0*(1+rng.random(40)); a = max(abs((A3*np.exp(1j*T*L3)).sum()) for T in Ts)/X**G.delta; b = max(abs((A4*np.exp(1j*T*L4)).sum()) for T in Ts)/X**G.delta
        print('  T0=%-8g kappa=%.2f  Cor.3: %.4f   Cor.4: %.4f   (random size ~ %.4f)' % (T0, np.log(X)/np.log(T0) if T0 > 1 else np.inf, a, b, 2.5*np.sqrt((A3**2).sum())/X**G.delta), flush=True)
    print('time %.0f' % (time.time()-t))
