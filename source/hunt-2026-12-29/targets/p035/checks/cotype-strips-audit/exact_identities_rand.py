#!/usr/bin/env python3
"""Exact (rational) check of the identities and of the explicit inequalities of NOTE-COTYPE-STRIPS.md, Sections 0,1,3,4.

A finite probability space {xi_1..xi_J} (rational vectors) replaces the Gaussian measure: none of the statements checked here
uses Gaussianity.  T_xi is an ARBITRARY closed current (independent of xi), nu_b = E|N_xi(b)| + eps0 |b|.
chi_b are arbitrary rationals in [0,1] in the check of (3.3) (the identity is purely algebraic).
"""
import random, sys, itertools
from fractions import Fraction as Fr

rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def rr(lo=-5, hi=5, den=7):
    return Fr(rnd.randint(lo*den, hi*den), den)

# ---------- C^2 cut-off, rational --------------------------------------------------------------
def g0_int(s):
    """integral from 0 to s of g0, g0(s) = 1-(6s^5-15s^4+10s^3) on [0,1]"""
    if s <= 0: return s
    if s >= 1: return Fr(1, 2)
    return s - (s**6 - 3*s**5 + Fr(5, 2)*s**4)
def psi0(s):
    if s < 0: return -psi0(-s)
    if s <= 1: return s
    return 1 + g0_int(s-1)
def psi0p(s):
    s = abs(s)
    if s <= 1: return Fr(1)
    if s >= 2: return Fr(0)
    x = s-1
    return 1-(6*x**5-15*x**4+10*x**3)

class Setup:
    def __init__(self, parts, r, L0, tau, n, J):
        self.k1 = len(parts)-1
        self.parts = parts                   # parts[k][c] = id of the cell of level k containing c
        self.r = [None]+list(r)+[Fr(0)]      # r[1..k1], r[k1+1]=0
        self.m = len(parts[0])               # number of strands
        self.L0, self.tau, self.n, self.J = Fr(L0), Fr(tau), n, J
        self.Nt = int(self.L0/self.tau)
        k1 = self.k1
        assert self.tau < self.r[k1]/16
        self.tk = [None]+[self.r[k]/4 for k in range(1, k1+1)]+[self.tau]
        self.mk = [None]+[int(self.tk[k]/self.tau) for k in range(1, k1+2)]
        for k in range(1, k1+2): assert self.Nt % self.mk[k] == 0
        self.cells = [sorted(set(parts[k])) for k in range(k1+1)]
        self.mem = [{b: [c for c in range(self.m) if parts[k][c] == b] for b in self.cells[k]} for k in range(k1+1)]
        self.par = [None]+[{b: parts[k-1][self.mem[k][b][0]] for b in self.cells[k]} for k in range(1, k1+1)]
        self.ch = [{b: [bb for bb in self.cells[k+1] if self.par[k+1][bb] == b] for b in self.cells[k]} for k in range(k1)]
        self.edges = []                      # (c,c',k0)
        for c in range(self.m):
            for cc in range(c+1, self.m):
                k0 = min(k for k in range(k1+1) if parts[k][c] != parts[k][cc])
                self.edges.append((c, cc, k0))

    # random 1-Lipschitz f: scaled by an exact bound for the Lipschitz constant (sup over coordinates, times n)
    def random_f(self):
        f = [[[Fr(0)]*self.n for _ in range(self.m)] for _ in range(self.Nt+1)]
        for i in range(self.n):
            # sum over levels of (random triangular waves depending on the cell)
            for k in range(self.k1+1):
                rk = self.r[k] if k >= 1 else self.L0
                for b in self.cells[k]:
                    per = max(1, int(rk/self.tau)//rnd.choice([1, 2, 4]))
                    val = [rr(-3, 3)*rk for _ in range(self.Nt//per+2)]
                    for t in range(self.Nt+1):
                        q, s = divmod(t, per)
                        x = val[q]*(1-Fr(s, per))+val[q+1]*Fr(s, per)
                        for c in self.mem[k][b]: f[t][c][i] += x
        lip = Fr(0)
        for i in range(self.n):
            for t in range(self.Nt+1):
                for c in range(self.m):
                    if t < self.Nt: lip = max(lip, abs(f[t+1][c][i]-f[t][c][i])/self.tau)
                for (c, cc, k0) in self.edges:
                    lip = max(lip, abs(f[t][c][i]-f[t][cc][i])/self.r[k0])
        lip *= Fr(3, 2) if self.n == 2 else self.n     # sqrt(2) <= 3/2
        return [[[x/lip for x in f[t][c]] for c in range(self.m)] for t in range(self.Nt+1)]

    def random_closed(self, dens=0.15):
        """phi[t][c] on the tau-interval t, jj[t][e] on the horizontal edges at the grid time t"""
        jj = [[Fr(0)]*len(self.edges) for _ in range(self.Nt+1)]
        phi = [[Fr(0)]*self.m for _ in range(self.Nt)]
        cur = [Fr(0)]*self.m
        for t in range(self.Nt):
            for ie, (c, cc, k0) in enumerate(self.edges):
                if rnd.random() < dens:
                    a = rr(-3, 3); jj[t][ie] += a; cur[c] -= a; cur[cc] += a
            phi[t] = cur[:]
        for ie, (c, cc, k0) in enumerate(self.edges):
            if c == 0:
                a = -cur[cc]; jj[self.Nt][ie] += a; cur[c] -= a; cur[cc] += a
        assert all(x == 0 for x in cur)
        return phi, jj

def main():
    # random non-homogeneous tree (single-child cells allowed); every level separates at least two points
    k1 = rnd.choice([1, 2, 3, 3]); m = rnd.randint(2+(k1 > 1), 8)
    while True:
        levels = [list(range(m))]
        for k in range(k1):
            cur = levels[0]; q = max(cur)+1
            tgt = 1 if k == k1-1 else rnd.randint(2, max(2, q-1))
            lab = [rnd.randrange(tgt) for _ in range(q)]
            used = sorted(set(lab)); lab = [used.index(x) for x in lab]
            levels.insert(0, [lab[x] for x in cur])
        if all(max(levels[k+1]) > max(levels[k]) for k in range(k1)) and max(levels[0]) == 0: break
    parts = levels
    exps = sorted(rnd.sample(range(0, 5), k1))
    r = [Fr(1, 2**e) for e in exps]
    n, J = rnd.choice([2, 3]), 4
    S = Setup(parts, r, 1, r[-1]/32, n, J)
    dens = rnd.choice([0.003, 0.02, 0.15, 0.5])
    k1, Nt, m = S.k1, S.Nt, S.m
    print("levels", k1, "strands", m, "time steps", Nt, "cells", [len(c) for c in S.cells])
    f = S.random_f()
    xis = [[rr(-2, 2) for _ in range(n)] for _ in range(J)]
    Ts = [S.random_closed(dens) for _ in range(J)]
    A = rnd.choice([Fr(1, 20), Fr(1, 3), Fr(1)])            # small: the clipping is active very often
    print('partitions', parts, 'r', [str(x) for x in r], 'dens', dens, 'A', A, 'n', n)
    ok = lambda name, cond: print(("ok   " if cond else "FAIL ")+name) or (cond or sys.exit(1))

    # ---- fluxes
    N = [[{b: [sum(T[0][t][c] for c in S.mem[k][b]) for t in range(Nt)] for b in S.cells[k]} for k in range(k1+1)] for T in Ts]
    ok("N(t,C)=0", all(x == 0 for j in range(J) for x in N[j][0][0]))
    mass = [S.tau*sum(abs(x) for row in T[0] for x in row)+sum(S.r[S.edges[ie][2]]*abs(x) for row in T[1] for ie, x in enumerate(row)) for T in Ts]
    def varR(a): return abs(a[0])+abs(a[-1])+sum(abs(a[i+1]-a[i]) for i in range(len(a)-1))
    def var(a, lo=0, hi=None):
        hi = len(a) if hi is None else hi
        return sum(abs(a[i+1]-a[i]) for i in range(lo, hi-1))
    lhs = [sum(S.r[k]*varR(N[j][k][b]) for k in range(1, k1+1) for b in S.cells[k]) for j in range(J)]
    ok("(0.1) %s <= 4|T|" % [float(lhs[j]/mass[j]) for j in range(J)], all(lhs[j] <= 4*mass[j] for j in range(J)))
    # jump = inflow
    good = True
    for j in range(J):
        for k in range(1, k1+1):
            for b in S.cells[k]:
                a = [Fr(0)]+N[j][k][b]+[Fr(0)]
                for t in range(Nt+1):
                    infl = sum((x if parts[k][S.edges[ie][1]] == b else 0)-(x if parts[k][S.edges[ie][0]] == b else 0) for ie, x in enumerate(Ts[j][1][t]))
                    good &= (a[t+1]-a[t] == infl)
    ok("jump of N(.,b) = net inflow", good)
    ET = sum(mass)/J
    Pi = ET/2                        # only the relation E|T| <= 2 Pi is used
    eps0 = Pi/(m*S.L0)
    nu = [{b: [sum(abs(N[j][k][b][t]) for j in range(J))/J+eps0*len(S.mem[k][b]) for t in range(Nt)] for b in S.cells[k]} for k in range(k1+1)]
    SS = [{b: [sum(nu[k+1][bb][t] for bb in S.ch[k][b]) for t in range(Nt)] for b in S.cells[k]} for k in range(k1)]
    beta = [{b: [SS[k][b][t]-nu[k][b][t] for t in range(Nt)] for b in S.cells[k]} for k in range(k1)]
    ok("beta>=0", all(x >= 0 for k in range(k1) for b in S.cells[k] for x in beta[k][b]))
    ok("(1.2)", all(sum(beta[k][b][t] for k in range(k1) for b in S.cells[k]) <= sum(nu[k1][c][t] for c in range(m)) for t in range(Nt))
       and S.tau*sum(nu[k1][c][t] for c in range(m) for t in range(Nt)) <= 3*Pi)
    v13 = sum(S.r[k]*var(nu[k][b]) for k in range(1, k1+1) for b in S.cells[k])
    ok("(1.3) %.4f <= 8" % float(v13/Pi), v13 <= 8*Pi)

    # ---- averages
    def I_int(arr, k, i):   # integral over the i-th interval of D_k
        q = S.mk[k]; return S.tau*sum(arr[i*q:(i+1)*q])
    nD = [None]+[Nt//S.mk[k] for k in range(1, k1+2)]
    nuI = [None if k == 0 else {b: [I_int(nu[k][b], k, i) for i in range(nD[k])] for b in S.cells[k]} for k in range(k1+1)]   # nu(I,b), b in Q_k, I in D_k
    nuIp = [{b: [I_int(nu[k][b], k+1, i) for i in range(nD[k+1])] for b in S.cells[k]} for k in range(k1+1)]                # nu(I,b), b in Q_k, I in D_{k+1}
    SI = [{b: [I_int(SS[k][b], k+1, i) for i in range(nD[k+1])] for b in S.cells[k]} for k in range(k1)]
    w = [None]+[{bb: [nuI[k][bb][i]/SI[k-1][S.par[k][bb]][i] for i in range(nD[k])] for bb in S.cells[k]} for k in range(1, k1+1)]
    def Wval(k, bb, g):  # g = index of grid time in G_k, bb in Q_k
        b = S.par[k][bb]; im, ip = g-1, g
        if g == 0: im = 0
        if g == nD[k]: ip = g-1
        return (nuI[k][bb][im]+nuI[k][bb][ip])/(SI[k-1][b][im]+SI[k-1][b][ip])
    W = [None]+[{bb: [Wval(k, bb, g) for g in range(nD[k]+1)] for bb in S.cells[k]} for k in range(1, k1+1)]
    good = True; Delta = [dict() for _ in range(k1)]
    for k in range(k1):
        for b in S.cells[k]:
            Delta[k][b] = []
            for i in range(nD[k+1]):
                lo, hi = max(0, (i-1))*S.mk[k+1], min(nD[k+1], i+2)*S.mk[k+1]
                vv = sum(var(nu[k+1][bb], lo, hi) for bb in S.ch[k][b])
                tot = 0
                for g in (i, i+1):
                    d = sum(abs(W[k+1][bb][g]-w[k+1][bb][i]) for bb in S.ch[k][b]); tot += d
                    good &= SI[k][b][i]*d <= 2*S.tk[k+1]*vv
                Delta[k][b].append(tot); good &= tot <= 4
    ok("(1.4), Delta<=4", good)
    s16 = sum(SI[k][b][i]*Delta[k][b][i] for k in range(k1) for b in S.cells[k] for i in range(nD[k+1]))
    ok("(1.6) %.4f <= 24" % float(s16/Pi), s16 <= 24*Pi)

    add = lambda a, b: [x+y for x, y in zip(a, b)]
    sub = lambda a, b: [x-y for x, y in zip(a, b)]
    sc = lambda s, a: [s*x for x in a]
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    zero = [Fr(0)]*n
    # fbar[k][b] on G_{k+1}
    fbar = [None]*(k1+1)
    fbar[k1] = {c: [f[t][c] for t in range(Nt+1)] for c in range(m)}
    for k in range(k1-1, -1, -1):
        fbar[k] = {}
        ratio = S.mk[k+1]//S.mk[k+2]
        for b in S.cells[k]:
            fbar[k][b] = []
            for g in range(nD[k+1]+1):
                x = zero
                for bb in S.ch[k][b]: x = add(x, sc(W[k+1][bb][g], fbar[k+1][bb][g*ratio]))
                fbar[k][b].append(x)
    ratio = [None]+[S.mk[k]//S.mk[k+1] for k in range(1, k1+1)]
    good = True
    for k in range(k1+1):
        for b in S.cells[k]:
            for g in range(nD[k+1]+1):
                for gg in range(g+1, min(nD[k+1]+1, g+12)):
                    bd = S.r[k+1]+(gg-g)*S.tk[k+1]
                    good &= dot(sub(fbar[k][b][g], fbar[k][b][gg]), sub(fbar[k][b][g], fbar[k][b][gg])) <= bd*bd
    ok("|fbar_b(t)-fbar_b(t')| <= r_{k+1}+|t-t'|", good)
    yp = [{b: [sc(1/S.tk[k+1], sub(fbar[k][b][i+1], fbar[k][b][i])) for i in range(nD[k+1])] for b in S.cells[k]} for k in range(k1+1)]  # y_b(I), I in D_{k+1}
    y = [None]+[{b: [sc(1/S.tk[k], sub(fbar[k][b][(i+1)*ratio[k]], fbar[k][b][i*ratio[k]])) for i in range(nD[k])] for b in S.cells[k]} for k in range(1, k1+1)]  # I in D_k
    ok("|y_b|<=9", all(dot(x, x) <= 81 for k in range(k1+1) for b in S.cells[k] for x in yp[k][b]) and all(dot(x, x) <= 81 for k in range(1, k1+1) for b in S.cells[k] for x in y[k][b]))
    ok("y_b(I) = mean of y_b(I')", all(y[k][b][i] == sc(Fr(1, ratio[k]), [sum(yp[k][b][ii][q] for ii in range(i*ratio[k], (i+1)*ratio[k])) for q in range(n)]) for k in range(1, k1+1) for b in S.cells[k] for i in range(nD[k])))
    # registers
    u = [None]+[{b: [sub(fbar[k][b][g*ratio[k]], fbar[k-1][S.par[k][b]][g]) for g in range(nD[k]+1)] for b in S.cells[k]} for k in range(1, k1+1)]
    ok("sum W u = 0, |u|<=r_k", all([sum(W[k][bb][g]*u[k][bb][g][q] for bb in S.ch[k-1][b]) for q in range(n)] == zero for k in range(1, k1+1) for b in S.cells[k-1] for g in range(nD[k]+1))
       and all(dot(x, x) <= S.r[k]**2 for k in range(1, k1+1) for b in S.cells[k] for x in u[k][b]))
    z = [None]*(k1+1)
    for k in range(1, k1+1):
        z[k] = {}
        for b in S.cells[k]:
            arr = []
            for g in range(nD[k+1]+1):
                q, s = divmod(g, ratio[k])
                if s == 0: arr.append(sub(fbar[k][b][g], fbar[k][b][g])); continue
                la = Fr(s, ratio[k])
                arr.append(sub(fbar[k][b][g], add(sc(1-la, fbar[k][b][q*ratio[k]]), sc(la, fbar[k][b][(q+1)*ratio[k]]))))
            z[k][b] = arr
    ok("|z_b|<=tau_k+diam b<=r_k", all(dot(x, x) <= (S.tk[k]+S.r[k+1])**2 for k in range(1, k1+1) for b in S.cells[k] for x in z[k][b]) and all(S.tk[k]+S.r[k+1] <= S.r[k] for k in range(1, k1+1)))
    def interp(arr, q, t):     # arr on a grid with step q (in units of tau), value at the fine grid time t
        g, s = divmod(t, q)
        if s == 0: return arr[g]
        la = Fr(s, q)
        if isinstance(arr[g], list): return add(sc(1-la, arr[g]), sc(la, arr[g+1]))
        return (1-la)*arr[g]+la*arr[g+1]
    good = True
    for t in range(Nt+1):
        base = interp(fbar[0][0], S.mk[1], t)
        for c in range(m):
            x = base
            for k in range(1, k1+1):
                b = parts[k][c]
                x = add(x, add(interp(u[k][b], S.mk[k], t), interp(z[k][b], S.mk[k+1], t)))
            good &= (x == f[t][c])
    ok("(1.5)", good)
    # eta_b
    good = True; eta = [dict() for _ in range(k1)]
    for k in range(k1):
        for b in S.cells[k]:
            eta[k][b] = []
            for i in range(nD[k+1]):
                e1 = yp[k][b][i]
                for bb in S.ch[k][b]: e1 = sub(e1, sc(w[k+1][bb][i], y[k+1][bb][i]))
                e2 = zero
                for bb in S.ch[k][b]:
                    e2 = add(e2, sc(W[k+1][bb][i+1]-w[k+1][bb][i], u[k+1][bb][i+1]))
                    e2 = sub(e2, sc(W[k+1][bb][i]-w[k+1][bb][i], u[k+1][bb][i]))
                e2 = sc(1/S.tk[k+1], e2)
                good &= (e1 == e2) and dot(e1, e1) <= (8*Delta[k][b][i])**2
                eta[k][b].append(e1)
    ok("eta_b formula, |eta|<=8 Delta", good)
    # Lemma 1
    E_space = sum(nuI[k+1][bb][i]*dot(sub(y[k+1][bb][i], yp[k][b][i]), sub(y[k+1][bb][i], yp[k][b][i])) for k in range(k1) for b in S.cells[k] for bb in S.ch[k][b] for i in range(nD[k+1]))
    E_time = sum(nuIp[k][b][ii]*dot(sub(yp[k][b][ii], y[k][b][ii//ratio[k]]), sub(yp[k][b][ii], y[k][b][ii//ratio[k]])) for k in range(1, k1+1) for b in S.cells[k] for ii in range(nD[k+1]))
    Th = [sum(nuIp[k][b][i]*dot(yp[k][b][i], yp[k][b][i]) for b in S.cells[k] for i in range(nD[k+1])) for k in range(k1+1)]
    Thp = [None]+[sum(nuI[k][b][i]*dot(y[k][b][i], y[k][b][i]) for b in S.cells[k] for i in range(nD[k])) for k in range(1, k1+1)]
    # exact form of the space identity
    sp = sum(Thp[k+1] for k in range(k1))-sum(SI[k][b][i]*dot(yp[k][b][i], yp[k][b][i]) for k in range(k1) for b in S.cells[k] for i in range(nD[k+1])) \
        + 2*sum(SI[k][b][i]*dot(yp[k][b][i], eta[k][b][i]) for k in range(k1) for b in S.cells[k] for i in range(nD[k+1]))
    ok("Lemma 1, space identity", sp == E_space)
    ok("Lemma 1, space inequality", E_space <= sum(Thp[k+1]-Th[k] for k in range(k1))+144*s16)
    vt = sum(S.tk[k]*sum(var(nu[k][b], i*S.mk[k], (i+1)*S.mk[k]) for i in range(nD[k])) for k in range(1, k1+1) for b in S.cells[k])
    ok("Lemma 1, time inequality", E_time <= sum(Th[k]-Thp[k] for k in range(1, k1+1))+162*vt)
    ok("Lemma 1: E1/Pi = %.4f, (Theta_k1-Theta_0)/Pi = %.4f" % (float((E_space+E_time)/Pi), float((Th[k1]-Th[0])/Pi)), E_space+E_time <= Th[k1]-Th[0]+144*s16+162*vt)

    # ---- Section 3, for every xi of the finite probability space, with arbitrary chi
    psi = lambda s: A*psi0(s/A)
    psip = lambda s: psi0p(s/A)
    kap = lambda s: s-psi(s)
    for j in range(J):
        xi = xis[j]
        X = [None]+[{b: [dot(xi, x) for x in u[k][b]] for b in S.cells[k]} for k in range(1, k1+1)]
        ze = [None]+[{b: [dot(xi, x) for x in z[k][b]] for b in S.cells[k]} for k in range(1, k1+1)]
        Yp = [{b: [dot(xi, x) for x in yp[k][b]] for b in S.cells[k]} for k in range(k1+1)]
        Y = [None]+[{b: [dot(xi, x) for x in y[k][b]] for b in S.cells[k]} for k in range(1, k1+1)]
        psik = lambda k, s: S.r[k]*psi(s/S.r[k])
        kapk = lambda k, s: s-psik(k, s)
        R = [None]+[{b: [psik(k, X[k][b][g])-sum(W[k][bb][g]*psik(k, X[k][bb][g]) for bb in S.ch[k-1][S.par[k][b]]) for g in range(nD[k]+1)] for b in S.cells[k]} for k in range(1, k1+1)]
        zh = [None]+[{b: [psik(k, x) for x in ze[k][b]] for b in S.cells[k]} for k in range(1, k1+1)]
        good = all(X[k][b][g]-R[k][b][g] == kapk(k, X[k][b][g])-sum(W[k][bb][g]*kapk(k, X[k][bb][g]) for bb in S.ch[k-1][S.par[k][b]]) for k in range(1, k1+1) for b in S.cells[k] for g in range(nD[k]+1))
        good &= all(abs(x) <= 4*A*S.r[k] for k in range(1, k1+1) for b in S.cells[k] for x in R[k][b]) and all(abs(x) <= 2*A*S.r[k] for k in range(1, k1+1) for b in S.cells[k] for x in zh[k][b])
        U = [[sum(interp(R[k][parts[k][c]], S.mk[k], t)+interp(zh[k][parts[k][c]], S.mk[k+1], t) for k in range(1, k1+1)) for c in range(m)] for t in range(Nt+1)]
        good &= all(abs(U[t][c]-U[t][cc]) <= 24*A*S.r[k0] for t in range(Nt+1) for (c, cc, k0) in S.edges)
        slope = max(abs(U[t+1][c]-U[t][c])/S.tau for t in range(Nt) for c in range(m))
        ok("xi_%d: X-R identity, |R|, |zhat|, (3.1); max |d_t U|/A = %.3f" % (j, float(slope/A)), good)
        phi, jj = Ts[j]
        pairing = sum((U[t+1][c]-U[t][c])*phi[t][c] for t in range(Nt) for c in range(m))+sum((U[t][cc]-U[t][c])*jj[t][ie] for t in range(Nt+1) for ie, (c, cc, k0) in enumerate(S.edges))
        ok("xi_%d: <U,T>=0" % j, pairing == 0)
        # (3.3) pointwise in t, arbitrary chi
        chi = [{b: [Fr(rnd.randint(0, 5), 5) for t in range(Nt)] for b in S.cells[k]} for k in range(k1+1)]
        F = [{b: [chi[k][b][t]*N[j][k][b][t] for t in range(Nt)] for b in S.cells[k]} for k in range(k1+1)]
        Zp = [{b: [psi(x) for x in Yp[k][b]] for b in S.cells[k]} for k in range(k1+1)]
        Z = [None]+[{b: [psi(x) for x in Y[k][b]] for b in S.cells[k]} for k in range(1, k1+1)]
        dR = [None]+[{b: [(R[k][b][i+1]-R[k][b][i])/S.tk[k] for i in range(nD[k])] for b in S.cells[k]} for k in range(1, k1+1)]
        dz = [None]+[{b: [(zh[k][b][i+1]-zh[k][b][i])/S.tk[k+1] for i in range(nD[k+1])] for b in S.cells[k]} for k in range(1, k1+1)]
        good = True
        for t in range(Nt):
            ii = [None]+[t//S.mk[k] for k in range(1, k1+2)]
            lhs = sum((Zp[k1][c][ii[k1+1]]-(U[t+1][c]-U[t][c])/S.tau)*phi[t][c] for c in range(m))
            rhs = sum(Zp[k1][c][ii[k1+1]]*(1-chi[k1][c][t])*phi[t][c] for c in range(m))
            for k in range(k1):
                for b in S.cells[k]:
                    gam = F[k][b][t]-sum(F[k+1][bb][t] for bb in S.ch[k][b])
                    rhs -= Zp[k][b][ii[k+1]]*gam
            for k in range(1, k1+1):
                for b in S.cells[k]:
                    D = dR[k][b][ii[k]]+dz[k][b][ii[k+1]]
                    rhs -= D*(1-chi[k][b][t])*N[j][k][b][t]
                    de = dR[k][b][ii[k]]-(Z[k][b][ii[k]]-Zp[k-1][S.par[k][b]][ii[k]])
                    dep = dz[k][b][ii[k+1]]-(Zp[k][b][ii[k+1]]-Z[k][b][ii[k]])
                    rhs -= (de+dep)*F[k][b][t]
            good &= (lhs == rhs)
        ok("xi_%d: (3.3)" % j, good)
        # (4.1) and (ii)
        good = True
        for k in range(k1):
            for b in S.cells[k]:
                for i in range(nD[k+1]):
                    DY = {bb: Y[k+1][bb][i]-Yp[k][b][i] for bb in S.ch[k][b]}
                    s = {bb: (psik(k+1, X[k+1][bb][i+1])-psik(k+1, X[k+1][bb][i]))/S.tk[k+1] for bb in S.ch[k][b]}
                    for bb in S.ch[k][b]:
                        good &= DY[bb] == (X[k+1][bb][i+1]-X[k+1][bb][i])/S.tk[k+1]
                        if DY[bb] != 0:
                            a = s[bb]/DY[bb]; good &= 0 <= a <= 1
                            if max(abs(X[k+1][bb][i+1]), abs(X[k+1][bb][i])) <= A*S.r[k+1]: good &= a == 1
                    sig = {bb: s[bb]-DY[bb] for bb in S.ch[k][b]}
                    etp = (sum((W[k+1][bb][i+1]-w[k+1][bb][i])*psik(k+1, X[k+1][bb][i+1]) for bb in S.ch[k][b])
                           - sum((W[k+1][bb][i]-w[k+1][bb][i])*psik(k+1, X[k+1][bb][i]) for bb in S.ch[k][b]))/S.tk[k+1]
                    xe = dot(xi, eta[k][b][i])
                    good &= xe-etp == (sum((W[k+1][bb][i+1]-w[k+1][bb][i])*kapk(k+1, X[k+1][bb][i+1]) for bb in S.ch[k][b])
                                       - sum((W[k+1][bb][i]-w[k+1][bb][i])*kapk(k+1, X[k+1][bb][i]) for bb in S.ch[k][b]))/S.tk[k+1]
                    msig = sum(w[k+1][bb][i]*sig[bb] for bb in S.ch[k][b])
                    mean = 0
                    for bb in S.ch[k][b]:
                        de = dR[k+1][bb][i]-(psi(Y[k+1][bb][i])-psi(Yp[k][b][i]))
                        good &= de == sig[bb]-msig+xe-etp+kap(Y[k+1][bb][i])-kap(Yp[k][b][i])
                        mean += w[k+1][bb][i]*de
                    good &= mean == xe-etp+sum(w[k+1][bb][i]*(kap(Y[k+1][bb][i])-kap(Yp[k][b][i])) for bb in S.ch[k][b])
                    good &= sum(w[k+1][bb][i]*DY[bb] for bb in S.ch[k][b]) == -xe
        ok("xi_%d: (4.1), formula for eta-eta', means (ii)" % j, good)
        # 4.2
        good = True
        for k in range(1, k1+1):
            for b in S.cells[k]:
                for i in range(nD[k]):
                    q0 = i*S.mk[k]; G = [Fr(0)]
                    for t in range(q0, q0+S.mk[k]):
                        dep = dz[k][b][t//S.mk[k+1]]-(Zp[k][b][t//S.mk[k+1]]-Z[k][b][i]); G.append(G[-1]+S.tau*dep)
                    acc = Fr(0)
                    for s_, t in enumerate(range(q0, q0+S.mk[k]+1)):
                        good &= G[s_] == interp(zh[k][b], S.mk[k+1], t)-interp(ze[k][b], S.mk[k+1], t)+acc
                        good &= abs(G[s_]) <= 3*A*S.r[k]
                        if t < q0+S.mk[k]: acc += S.tau*(kap(Yp[k][b][t//S.mk[k+1]])-kap(Y[k][b][i]))
                    # Taylor: linear terms cancel at t^+
                    y0 = Y[k][b][i]
                    rem = sum(S.tk[k+1]*(kap(Yp[k][b][ii])-kap(y0)-(1-psip(y0))*(Yp[k][b][ii]-y0)) for ii in range(i*ratio[k], (i+1)*ratio[k]))
                    good &= G[-1] == rem
                    Fb = F[k][b]
                    lhs = sum(S.tau*(dz[k][b][t//S.mk[k+1]]-(Zp[k][b][t//S.mk[k+1]]-Z[k][b][i]))*Fb[t] for t in range(q0, q0+S.mk[k]))
                    rhs = G[-1]*Fb[q0+S.mk[k]-1]-sum(G[t-q0]*(Fb[t]-Fb[t-1]) for t in range(q0+1, q0+S.mk[k]))
                    good &= lhs == rhs
        ok("xi_%d: 4.2: formula for G_b, |G_b|<=3Ar_k, G_b(t+) = Taylor remainder, summation by parts" % j, good)
    print("ALL EXACT CHECKS PASSED (seed %s)" % (sys.argv[1] if len(sys.argv) > 1 else "1"))
main()
