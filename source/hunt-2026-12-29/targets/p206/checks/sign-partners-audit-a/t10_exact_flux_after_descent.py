"""Steps D and E of the text on the toy of t9c (all hypotheses of Lemmas 2.3 and 3.4 hold: P=27, nu=2=2s, 2nu=4<=|R-|=6,|R0|=7).
Takes Q^D, H^D (disjoint spectra, sign S^D), phi = -Q^D H^D, Phi(t)=(t,N1 t), F^(i) = {dist(.,F^C) <= i r1/5}, a real cover of the orbit space of T x T,
and checks: int phi=0, phi=0 on Phi^-1(F^(2)), the pairs of Lemma 3.4, their spectra, vanishing on Phi^-1(F^(1)), exact total flux 0.
"""
import re, numpy as np
src = open('t9c_descent_admissible.py').read()
src = src.replace('for f_ in (5, 6, 7):', 'for f_ in (5,):').replace("np.savez(f't9c_N{N1}.npz', phi0=phi0, N1=N1, G=G)", "SAVE = (QD, HD, SD, tg, N1, G)")
exec(src)
QD, HD, SD, tg, N1, G = SAVE
from fluxlib import lemma32, lemma33
s = P//16; rho1 = r1/5
Yc = (N1*tg) % 1
lev = dist_FC(tg, Yc)/rho1                    # F^(i) = {lev <= i}
raw = -QD*HD
print('sup|Q^D H^D| on Phi^-1(F^(2)) (interpolation error of the grid):', np.abs(raw[lev <= 2]).max())
phi = np.where(lev <= 2, 0, raw); phi -= phi.sum()*(lev > 3)/(lev > 3).sum()
print('mean of -Q^D H^D: %.2e; change made to have phi=0 on F^(2) and mean 0 on the grid: %.2e' % (raw.mean(), np.abs(phi-raw).max()))
lam = np.sqrt(np.abs(phi).max()); nfib = G//P; assert G % P == 0 and N1 % P == 0
nu_, nv_ = 72, 1800                           # boxes: half sizes 1/(72P) and 1/1800, both < rho1/2 = 0.02/P = 1/1350
Jc = {}
def data(J):
    if J not in Jc: Jc[J] = (lemma32(P, s, J), lemma33(P, s, J))
    return Jc[J]
def sheets(a, b, r):
    U, V = np.meshgrid((a+np.linspace(-1, 1, 9))/(nu_*P), (b+np.linspace(-1, 1, 9))/nv_, indexing='ij')
    l = np.array([dist_FC((U+j/P) % 1, V % 1)/rho1 for j in range(P)]).reshape(P, -1)
    J = np.where(l.min(1) <= r)[0]; assert len(J) <= 2*s
    if len(J): assert l[J].max() <= r+1, (a, b, l[J].min(), l[J].max())
    return tuple(J.tolist())
F = phi.reshape(P, nfib); LEV = lev.reshape(P, nfib); phib = F.mean(0)
j = np.arange(P); W = np.exp(-2j*np.pi*np.outer(j, j)/P)/P; r = np.minimum(j, P-j)
neg = {0: r <= s, 1: np.isin(j, np.mod(2*np.arange(-s, s+1), P)), 2: (r > 0) & (r <= 2*s)}
A1 = np.zeros((P, nfib)); B1_ = np.zeros((P, nfib)); tot = np.zeros((P, nfib)); Asum = [np.zeros((P, nfib)), np.zeros((P, nfib))]
bad = 0; van = 0; bA = bB = 0; J1 = {}; J2 = {}
for i in range(nfib):
    x = (i/G)*nu_*P; y = Yc[i]*nv_; a0, b0 = int(np.floor(x)), int(np.floor(y)); fa, fb = x-a0, y-b0
    act = [(a0+da, b0+db, (fa if da else 1-fa)*(fb if db else 1-fb)) for da in (0, 1) for db in (0, 1)]
    al1 = np.zeros(P); al2 = np.zeros(P)
    for a, b, om in act:
        k = (a, b % nv_)
        if k not in J2: J2[k] = sheets(a, b, 2); J1[k] = sheets(a, b, 1)
        x1, x2 = data(J2[k])[1]; al1 += om*x1; al2 += om*x2
    A1[:, i] = phib[i]*al1/lam; B1_[:, i] = lam*al2; tot[:, i] = A1[:, i]*B1_[:, i]
    psi = F[:, i]-phib[i]*al1*al2; fr = LEV[:, i] <= 1
    bad = max(bad, np.abs((W@B1_[:, i])[~neg[2] & (r > 0)]).max()/lam, abs((W@B1_[:, i])[0]/lam-1))
    van = max(van, np.abs(A1[fr, i]).max(initial=0), np.abs(B1_[fr, i]).max(initial=0))
    for a, b, om in act:
        k = (a, b % nv_); B0, B1v, L0, L1, _ = data(J1[k])[0]
        assert np.abs(psi[list(J1[k])]).max(initial=0) < 1e-14
        for q, (Bv, Lm) in enumerate(((B0, L0), (B1v, L1))):
            A = om*(Lm@psi)/lam; B = lam*Bv; tot[:, i] += A*B; Asum[q][:, i] += A
            bad = max(bad, np.abs((W@A)[neg[q]]).max()/lam, np.abs((W@B)[~neg[q]]).max()/lam)
            van = max(van, np.abs(A[fr]).max(initial=0), np.abs(B[fr]).max(initial=0)); bA = max(bA, np.abs(A).max()/lam); bB = max(bB, np.abs(B).max()/lam)
n = np.arange(G); rn = np.minimum(n % P, P-n % P); FF = lambda z: np.abs(np.fft.fft(z.reshape(-1))/G)
print(f'boxes used {len(J1)}, different J {len(Jc)}, lambda={lam:.2e}; fibrewise forbidden spectrum {bad:.1e}; on Phi^-1(F^(1)): {van:.1e}; sup|A|/lam {bA:.1f}, sup|B|/lam {bB:.1f}')
print(f'global FFT: first A on {{pi2=-1}} {FF(A1)[(rn>0)&(rn<=2*s)].max():.1e}, first A at n=0 {FF(A1)[0]:.1e}; first B off {{pi2=-1}}, n!=0: {FF(B1_)[(~((rn>0)&(rn<=2*s)))&(n>0)].max():.1e}, at n=0: {FF(B1_)[0]/lam:.6f} lambda')
print(f'            sum of the A of type pi0 on |n|_P<=s: {FF(Asum[0])[rn<=s].max():.1e}; type pi1 on n=2r mod P: {FF(Asum[1])[np.isin(n%P, np.mod(2*np.arange(-s,s+1),P))].max():.1e}')
print(f'total flux Q^D H^D + sum A_nu B_nu: sup {np.abs((QD*HD).reshape(P,nfib)+tot).max():.1e}  (sum A_nu B_nu - phi: {np.abs(tot-F).max():.1e}; sup|Q^D H^D| = {np.abs(QD*HD).max():.1e})')
