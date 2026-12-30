"""Independent numerical checks of Section 1 (Lemma 1.2, Lemma 1.3, (1.1), (1.2), (1.3), wave (e)).
High precision (mpmath) for Lemma 1.2/1.3, FFT for the pattern statements."""
import itertools, random
import numpy as np
import mpmath as mp
mp.mp.dps = 40
random.seed(1)

def e(x): return mp.expjpi(2*x)

def pattern(K, typ):
    if typ == 'cot1':
        return [1 if c == 1 else -1 for c in range(K)]
    if typ == 'tan1':
        return [-1 if c == 0 else 1 for c in range(K)]
    q, s = typ
    return [1 if c in (1, 1+q) else -1 for c in range(K)]

def S_apply(K, alpha, a):
    # multiplier alpha(c) on the characters j -> e(cj/K)
    ahat = [sum(a[j]*e(-mp.mpf(c*j)/K) for j in range(K))/K for c in range(K)]
    return [sum(alpha[c]*ahat[c]*e(mp.mpf(c*j)/K) for c in range(K)) for j in range(K)]

def S_apply_kernel(K, alpha, a):
    k = [sum(alpha[c]*e(-mp.mpf(c*j)/K) for c in range(K))/K for j in range(K)]
    return [sum(k[l]*a[(j+l) % K] for l in range(K)) for j in range(K)]

def mode(K, typ, om):
    xi = [mp.cot(w) for w in om]; ze = [mp.tan(w) for w in om]
    if typ == 'tan1':
        return [1+1j*z for z in ze], sum(ze)/K, [1+z*z for z in ze]
    if typ == 'cot1':
        h = [e(mp.mpf(j)/K) for j in range(K)]
        return [1j*(xi[j]+1j)*h[j] for j in range(K)], sum(xi)/K, [1+x*x for x in xi]
    q, s = typ
    C0 = sum(xi)/K
    Cq = sum(xi[j]*e(-mp.mpf(q*j)/K) for j in range(K))/K
    g = Cq/abs(Cq)
    h = [(e(mp.mpf(j)/K)-s*g*e(mp.mpf((1+q)*j)/K))/mp.sqrt(2) for j in range(K)]
    gam = mp.arg(Cq)
    E = [(1+xi[j]**2)*(1-s*mp.cos(2*mp.pi*q*j/K+gam)) for j in range(K)]
    return [1j*(xi[j]+1j)*h[j] for j in range(K)], C0-s*abs(Cq), E

def types(K):
    return ['cot1', 'tan1']+[(q, s) for q in range(1, (K-1)//2+1) for s in (1, -1)]

worst = {}
def upd(k, v):
    worst[k] = max(worst.get(k, mp.mpf(0)), v)

minE_two = {}
for K in (5, 7, 11, 13):
    for trial in range(12):
        om = [mp.mpf(random.random())*2*mp.pi for _ in range(K)]
        for typ in types(K):
            al = pattern(K, typ)
            assert al[0] == -1
            a, kap, E = mode(K, typ, om)
            Sa = S_apply(K, al, a); Sa2 = S_apply_kernel(K, al, a)
            upd('S kernel vs multiplier', max(abs(x-y) for x, y in zip(Sa, Sa2)))
            u = [mp.expj(w) for w in om]
            res = [mp.conj(u[j])*a[j]+u[j]*Sa[j] for j in range(K)]
            upd('|a|^2=E', max(abs(abs(a[j])**2-E[j])/(1+E[j]) for j in range(K)))
            # (1) |res| <= 2|kappa||a|
            upd('(1) excess', max(abs(res[j])-2*abs(kap)*abs(a[j]) for j in range(K)))
            upd('(2)', abs(sum(E[j]*mp.sin(2*om[j]) for j in range(K))-2*K*kap)/(1+sum(E)))
            # (3) derivative by central difference
            for j in range(K):
                d = mp.mpf(10)**(-13)
                op = list(om); op[j] += d; omi = list(om); omi[j] -= d
                der = (mode(K, typ, op)[1]-mode(K, typ, omi)[1])/(2*d)
                want = (1 if typ == 'tan1' else -1)*E[j]/K
                upd('(3)', abs(der-want)/(1+E[j]**2))
            # (4)
            srt = sorted(E)
            if typ in ('cot1', 'tan1'): assert srt[0] >= 1-mp.mpf(10)**-30
            else:
                minE_two[K] = min(minE_two.get(K, mp.inf), srt[1]*K*K/2)
            # (5)
            for l in range(1, K):
                op = [om[(j+l) % K] for j in range(K)]
                a2, kap2, E2 = mode(K, typ, op)
                upd('(5) kappa', abs(kap2-kap)/(1+abs(kap)))
                upd('(5) E', max(abs(E2[j]-E[(j+l) % K])/(1+E2[j]) for j in range(K)))
                fac = 1 if typ == 'tan1' else e(-mp.mpf(l)/K)
                upd('(5) a', max(abs(a2[j]-fac*a[(j+l) % K])/(1+abs(a2[j])) for j in range(K)))
print('Lemma 1.2: worst errors')
for k, v in worst.items(): print('  ', k, mp.nstr(v, 5))
print('  second smallest E_j * K^2/2 for (q,s), minimum seen (must be >= 1):', {k: mp.nstr(v, 6) for k, v in minE_two.items()})

# exact resonance: tune last phase, check res = 0
print('\nLemma 1.3: random data, formula vs direct solution of the linear system')
wd = 0; wb = 0; wunique = mp.inf
for K in (5, 7, 11):
    for trial in range(30):
        c1 = mp.mpf('0.05')
        while True:
            om = [mp.mpf(random.random())*2*mp.pi for _ in range(K)]
            s = [mp.sin(w) for w in om]
            sig = sum(mp.cot(w) for w in om[1:])
            Th = mp.cos(om[0])+s[0]*sig
            if min(abs(x) for x in s[1:]) >= c1 and abs(Th) >= c1: break
        if trial % 3 == 0:  # s_0 = 0 exactly is allowed: phase 0 or pi
            om[0] = mp.mpf(0) if trial % 2 else mp.pi
            s[0] = mp.mpf(0) if trial % 2 else mp.sin(mp.pi)
            Th = mp.cos(om[0])+s[0]*sig
        R = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(K)]
        u = [mp.expj(w) for w in om]
        h = [e(mp.mpf(j)/K) for j in range(K)]
        RR = sum(mp.conj(h[l])*R[l]/s[l] for l in range(1, K))
        c = -(R[0]+s[0]*RR)/(2*Th)
        D = [None]*K
        D[0] = (R[0]*(sig-1j)-u[0]*RR)/(2j*Th)
        for j in range(1, K): D[j] = (R[j]+2*c*u[j]*h[j])/(2j*s[j])
        al = pattern(K, 'cot1')
        SD = S_apply(K, al, D)
        r = max(abs(mp.conj(u[j])*D[j]+u[j]*SD[j]+R[j]) for j in range(K))
        wd = max(wd, r)
        mR = max(abs(x) for x in R)
        wb = max(wb, max(abs(x) for x in D)/(2*K*c1**-3*mR))
        # matrix of the system, smallest singular value (uniqueness)
        M = mp.matrix(K, K)
        kker = [sum(al[cc]*e(-mp.mpf(cc*j)/K) for cc in range(K))/K for j in range(K)]
        for j in range(K):
            M[j, j] += mp.conj(u[j])
            for l in range(K): M[j, (j+l) % K] += u[j]*kker[l]
        wunique = min(wunique, abs(mp.det(M)))
print('   worst residual', mp.nstr(wd, 5), ' max |D|/(2K c1^-3 max|R|) =', mp.nstr(wb, 5), ' min |det| =', mp.nstr(wunique, 5))
