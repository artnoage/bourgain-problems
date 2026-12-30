"""Lemma 3.2 / 3.3 on Z/P as explicit matrices (own implementation)."""
import numpy as np

def B01(P, s, J, free=None):
    J = sorted(J); nf = 2*s-len(J)
    if free is None:
        free = []
        cand = [int(round(i*P/(2*s))) % P for i in range(2*s)]
        cand = [g for g in cand if g not in J] + [g for g in range(P) if g not in J]
        for g in cand:
            if len(free) == nf: break
            if g not in free: free.append(g)
    z = np.array([f/P for f in J]+[(g+1/3)/P for g in free])
    assert len(z) == 2*s
    x = np.arange(P)/P
    B0 = np.ones(P); B1 = np.ones(P)
    for zi in z:
        B0 *= 2*np.sin(np.pi*(x-zi)); B1 *= 2*np.sin(2*np.pi*(x-zi))
    B0[J] = 0; B1[J] = 0
    return B0/np.abs(B0).max(), B1/np.abs(B1).max()     # harmless normalisation

def real_exp(P, freqs):
    """real basis of span e(rj/P), r in symmetric set freqs"""
    j = np.arange(P); cols = []
    for r in sorted({min(r % P, (-r) % P) for r in freqs}):
        if r == 0: cols.append(np.ones(P)/np.sqrt(P))
        else:
            cols.append(np.cos(2*np.pi*r*j/P)*np.sqrt(2/P)); cols.append(np.sin(2*np.pi*r*j/P)*np.sqrt(2/P))
    return np.array(cols).T

def constrained_space(P, J, freqs):
    """orthonormal basis of real functions on Z/P, =0 on J, orthogonal to e(rj/P), r in freqs"""
    E = real_exp(P, freqs)
    Jc = np.setdiff1d(np.arange(P), J)
    EJ = E[Jc]
    q, r = np.linalg.qr(EJ, mode='complete')
    k = EJ.shape[1]
    N = np.zeros((P, len(Jc)-k)); N[Jc] = q[:, k:]
    return N

def lemma32(P, s, J, free=None):
    """returns B0,B1 and matrices L0,L1 with phi = (L0 phi) B0 + (L1 phi) B1 for phi=0 on J, sum phi=0"""
    J = list(J); B0, B1 = B01(P, s, J, free)
    N0 = constrained_space(P, J, range(-s, s+1))
    N1 = constrained_space(P, J, [2*r for r in range(-s, s+1)])
    M = np.concatenate([B0[:, None]*N0, B1[:, None]*N1], axis=1)
    U, S, Vt = np.linalg.svd(M, full_matrices=False)
    rank = int((S > 1e-10*S[0]).sum())
    assert rank == P-len(J)-1, (rank, P-len(J)-1)
    pinv = (Vt[:rank].T/S[:rank])@U[:, :rank].T
    L0 = N0@pinv[:N0.shape[1]]; L1 = N1@pinv[N0.shape[1]:]
    return B0, B1, L0, L1, S[rank-1]/S[0]

def lemma33(P, s, J, free=None):
    J = list(J); B0, _ = B01(P, s, J, free)
    a2 = B0**2/np.mean(B0**2)
    E = real_exp(P, range(-2*s, 2*s+1)); Jc = np.setdiff1d(np.arange(P), J)
    rhs = np.zeros(E.shape[1]); rhs[0] = np.sqrt(P)       # <a1,1/sqrt P> = sqrt P  <-> a1hat(0)=1
    sol = np.linalg.lstsq(E[Jc].T, rhs, rcond=None)[0]
    a1 = np.zeros(P); a1[Jc] = sol
    return a1, a2
