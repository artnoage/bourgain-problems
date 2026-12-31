"""Version 2 of NOTE-BOUNDED-EXPONENT-2: the explicit constants of Section 4 and Lemma 4 with K >= 1.

High precision (decimal, 60 digits).  For N = 2..400, several delta and several hypothetical values of
K(Lambda,L) the constants are computed in the order of the text, then K' is taken just above M_N C
(the worst case) and every inequality used in the text is tested.
"""
from decimal import Decimal as D, getcontext
import math
getcontext().prec = 60
getcontext().Emin = -10**15
getcontext().Emax = 10**15
one = D(1)
E = one.exp()

def factor(n):
    f = []; q = 2
    while q*q <= n:
        while n % q == 0:
            f.append(q); n //= q
        q += 1
    if n > 1: f.append(n)
    return f

def ceilD(x):
    return x.to_integral_value(rounding='ROUND_CEILING')

def lemma4_c(p, eta, rho, s):
    lp = D(p).ln()
    H = 16*lp/rho
    k = max(D(2), ceilD(8*s*H/rho))
    rho1 = rho/(8*E*k)
    c1 = rho1/(2*s)
    c = min(rho1*eta/H, c1/(p-1))
    return c, H, k, rho1, c1

bad = 0; cases = 0; cmax = D(0); L_eq = 0
which = {0:0, 1:0, 2:0}
eps = D(10)**-50
for N in range(2, 401):
    pf = factor(N); e = len(pf)
    lN = D(N).ln(); log2N = lN/D(2).ln()
    MN = D(2)**(e+1)*e*log2N
    eta = D(2)**(-e)/MN
    kappa2 = eta/(48*lN); kappa = kappa2.sqrt()
    cstar = kappa*eta.sqrt()/28
    for delta in (D('0.999'), D('0.5'), D('0.1'), D('0.01')):
        Ld = 1+4*lN/delta**4
        eps1 = kappa2*(-Ld).exp()
        sstar = 6*kappa2/eta
        rhostar = eps1*eta/(6*kappa2)
        ok = [0 < kappa <= 1, 0 < eta <= 1, 0 < rhostar <= 1,
              abs(sstar*8*lN-1) < eps, abs(rhostar/(eta/6*(-Ld).exp())-1) < eps,
              abs(kappa/14*eta.sqrt()/(2*cstar)-1) < eps]
        cs = {}
        for p in set(pf):
            ok.append(sstar <= 1/(8*D(p).ln())*(1+eps))
            cs[p] = lemma4_c(p, eta, rhostar, sstar)
        c = min(v[0] for v in cs.values())
        ok.append(0 < c < 1)
        cmax = max(cmax, c)
        L = max(one, 2/c)
        ok.append(1/L <= c/2*(1+eps))
        if L > 1: L_eq += 1
        for KE in (one, 1/c, D(10)**6/c**2, sstar**2/eps1*c, 7*sstar**2/eps1*c):
            KE = max(one, ceilD(KE)) if KE < D(10)**55 else KE
            terms = [one, sstar**2/(MN*eps1), KE/(c*MN)]
            C = max(terms); which[terms.index(C)] += 1
            K = C*(1+eps)            # K > C, as close as possible
            Kp = MN*K
            t = ok + [Kp >= 1, 1 >= 2*sstar, Kp >= 2*sstar, Kp >= sstar**2/eps1, c*Kp >= KE]
            # Lemma 3 with s' <= s_*/2 : s' <= K'/2, and the first term is at most eps1/2
            for K_Z in (eta*Kp, Kp, (eta*Kp+Kp)/2):
                sp = 3*kappa2*Kp/K_Z
                t += [sp <= sstar/2*(1+eps), sp <= Kp/2, sp**2/(2*Kp) <= eps1/2,
                      eps1*Kp/(2*sp) >= rhostar*Kp*(1-eps)]
            # Lemma 4 for K' : K' >= 1 gives K' >= 2 s_*, H K' >= 2, [s,2s] in [0,K']
            for p, (cp, H, k, r1, c1) in cs.items():
                t += [H*Kp >= 2, H >= 2, c <= cp, D(p).ln()*2*sstar <= D('0.25')*(1+eps)]
            cases += 1
            if not all(t):
                bad += 1; print('FAIL', N, delta, KE, [i for i, x in enumerate(t) if not x])
print('cases', cases, 'failures', bad, 'largest c', f'{cmax:.3e}')
print('term that gives the maximum in C (1, s*^2/(M eps1), K(Lambda,L)/(cM)):', which)

# Lemma 4 for general parameters: K = 1 is enough for K >= 2s and HK >= 2
bad = 0; n = 0
for p in (2, 3, 5, 7, 11, 101, 1009):
    for rho in (one, D('0.5'), D('0.01'), D('1e-6')):
        for f in (one, D('0.5'), D('0.001')):
            s = f/(8*D(p).ln()); H = 16*D(p).ln()/rho
            for eta in (one, D('0.1'), D('1e-4')):
                c, H_, k, r1, c1 = lemma4_c(p, eta, rho, s)
                n += 1
                if not (1 >= 2*s and H >= 2 and 1/c > 1 and 1/c >= H and r1 <= rho/(16*E)):
                    bad += 1; print('FAIL L4', p, rho, s, eta)
print('Lemma 4 parameters', n, 'failures', bad, '| max of 2s:', f'{1/(4*D(2).ln()):.4f}', '| min of H:', f'{16*D(2).ln():.4f}')

# e^{-L_delta} against N^{-8/delta^4}, and the constant of Step 5 of Proposition 3.1 of the other text
bad = 0
for N in range(2, 401):
    for delta in (D('0.999999'), D('0.9'), D('0.5'), D('0.1')):
        x = D(N).ln()/delta**4
        if not (8*x > 1+4*x and D('0.25') <= x): bad += 1
print('N^(-8/d^4) < e^(-L_d) for all tested N, delta; failures', bad)

# Second argument for K >= 1 in Lemma 4: for K <= 1/c the conclusion is trivial (V' = V, a maximal independent
# subset of A; needs c <= eta/log p), and for K > 1/c the two assumptions of the proof hold (needs 1/c > 2s, 2/H).
bad = 0; n = 0
for p in (2, 3, 5, 7, 11, 101, 1009):
    for rho in (one, D('0.5'), D('0.01'), D('1e-6')):
        for f in (one, D('0.5'), D('0.001')):
            s = f/(8*D(p).ln())
            for eta in (one, D('0.1'), D('1e-4')):
                c, H, k, r1, c1 = lemma4_c(p, eta, rho, s); n += 1
                if not (c <= eta/D(p).ln() and 1/c > 2*s and 1/c > 2/H): bad += 1
print('trivial range of Lemma 4: cases', n, 'failures', bad)

# rho_* s_* = eps_1, so s_*^2/eps_1 = s_*/rho_*; c <= rho_*^2 eta/(256 e log 2); hence the last term in C is the largest
bad = 0; n = 0
for N in range(2, 401):
    pf = factor(N); e = len(pf); lN = D(N).ln(); MN = D(2)**(e+1)*e*lN/D(2).ln(); eta = D(2)**(-e)/MN
    kappa2 = eta/(48*lN)
    for delta in (D('0.999'), D('0.5'), D('0.1')):
        eps1 = kappa2*(-(1+4*lN/delta**4)).exp(); ss = 6*kappa2/eta; rs = eps1*eta/(6*kappa2)
        c = min(lemma4_c(p, eta, rs, ss)[0] for p in set(pf)); n += 1
        if not (abs(rs*ss/eps1-1) < eps and c <= rs**2*eta/(256*E*D(2).ln()) and 1/(c*MN) > 1 and 1/c > ss**2/eps1):
            bad += 1
print('last term of C is the largest (K(Lambda,L) >= 1): cases', n, 'failures', bad)
