#!/usr/bin/env python3
"""Numerical test of  H = sum (2 pi n)^3 I_n - 3 sum I_n^2 + O(I^3)  with the TRUE KdV actions
   I_n = (2/pi) int_{gap n} arccosh(|Delta(lambda)|/2) d lambda,     L_u=-d^2/dx^2+u on [0,1]
(formula of Flaschka-McLaughlin as in [HK], Section 3.2, after an integration by parts).
Long double arithmetic for Delta (Taylor series), mpmath for the band edges.  Evidence only, not proof."""
import numpy as np, mpmath as mp
LD = np.longdouble
PI = LD('3.14159265358979323846264338327950288')
mp.mp.dps = 30

def coeffs(eps, modes):   # modes: dict n -> (a_n, b_n): u=eps*sum a sqrt2 cos + b sqrt2 sin ; returns complex c_k
    c = {}
    for n, (a, b) in modes.items():
        c[n] = eps*mp.mpc(a, -b)/mp.sqrt(2); c[-n] = mp.conj(c[n])
    return c

def edges(c, M=26, NG=9):
    """lambda_0 and gap edges n=1..NG from the Fourier matrices (periodic: even n, antiperiodic: odd n)"""
    out = {}
    for par in (0, 1):
        idx = list(range(-M, M+1)) if par == 0 else list(range(-M, M))
        A = mp.matrix(len(idx), len(idx))
        for i, k in enumerate(idx):
            for j, l in enumerate(idx):
                if i == j: A[i, j] = (2*mp.pi*(k+mp.mpf(par)/2))**2
                elif (k-l) in c: A[i, j] = c[k-l]
        ev = sorted(mp.eighe(A, eigvals_only=True))
        if par == 0:
            lam0 = ev[0]
            for n in range(2, NG+1, 2): out[n] = (ev[n-1], ev[n])
        else:
            for n in range(1, NG+1, 2): out[n] = (ev[n-1], ev[n])
    return lam0, out

def make_u_taylor(c, steps, deg):
    T = np.zeros((steps, deg+1), dtype=np.clongdouble)
    for k, ck in c.items():
        ckc = np.clongdouble(complex(0)) + LD(mp.nstr(ck.real, 25)) + 1j*LD(mp.nstr(ck.imag, 25))
        w = 2*PI*k
        for s in range(steps):
            x0 = LD(s)/steps
            ph = ckc*(np.cos(w*x0)+1j*np.sin(w*x0))
            f = ph
            for d in range(deg+1):
                T[s, d] += f
                f = f*(1j*w)/(d+1)
    return T.real

def Delta(lams, UT):
    steps, deg = UT.shape[0], UT.shape[1]-1
    h = LD(1)/steps
    lam = np.asarray(lams, dtype=LD)
    Y = np.array([[np.ones_like(lam), np.zeros_like(lam)], [np.zeros_like(lam), np.ones_like(lam)]], dtype=LD) # Y[i]=(y,y') of solution i
    for s in range(steps):
        new = []
        for i in range(2):
            y = [Y[i][0], Y[i][1]]
            for k in range(deg):
                acc = -lam*y[k]
                for j in range(k+1): acc = acc + UT[s, j]*y[k-j]
                y.append(acc/LD((k+1)*(k+2)))
            v = np.zeros_like(lam); dv = np.zeros_like(lam)
            for k in range(len(y)-1, -1, -1): v = v*h + y[k]
            for k in range(len(y)-1, 0, -1): dv = dv*h + k*y[k]
            new.append([v, dv])
        Y = np.array(new, dtype=LD)
    return Y[0][0] + Y[1][1]

def actions(c, NG=9, nodes=24, steps=20, deg=32):
    lam0, E = edges(c, NG=NG)
    UT = make_u_taylor(c, steps, deg)
    I = {}
    for n in range(1, NG+1):
        lo, hi = E[n]
        r = (hi-lo)/2; m = (hi+lo)/2
        if r < mp.mpf(10)**(-15): I[n] = mp.mpf(0); continue
        th = np.array([PI*(j+1)/(nodes+1) for j in range(nodes)], dtype=LD)
        lams = LD(mp.nstr(m, 25)) + LD(mp.nstr(r, 25))*np.cos(th)
        d = np.abs(Delta(lams, UT))/2 - 1
        q = 2*np.arcsinh(np.sqrt(np.maximum(d, 0)/2))
        I[n] = mp.mpf(2)/mp.pi * mp.mpf(str(np.sum(PI/(nodes+1)*LD(mp.nstr(r, 25))*np.sin(th)*q)))
    return I

def energies(c):
    H2 = sum((2*mp.pi*k)**2*abs(v)**2 for k, v in c.items())/2
    H3 = sum(c[k]*c[l]*c[-k-l] for k in c for l in c if (-k-l) in c).real
    J0 = sum(abs(v)**2 for v in c.values())/2
    return J0, H2+H3

if __name__ == '__main__':
    tests = {
      'modes 1,2':   {1: (1.0, 0.3), 2: (-0.7, 0.9)},
      'modes 1,3':   {1: (0.8, -0.5), 3: (1.1, 0.4)},
      'modes 1,2,3,4': {1: (0.6, 0.2), 2: (-0.5, 0.7), 3: (0.9, -0.3), 4: (0.4, 0.8)},
    }
    for name, md in tests.items():
        print(name)
        prev = None
        for e in (2.0, 1.0, 0.5, 0.25):
            c = coeffs(mp.mpf(e), md)
            I = actions(c)
            J0, H = energies(c)
            r0 = J0 - sum(2*mp.pi*n*x for n, x in I.items())
            r1 = H - sum((2*mp.pi*n)**3*x for n, x in I.items())
            q = 3*sum(x**2 for x in I.values())
            tot = 3*sum(I.values())**2
            r2 = r1 + q
            print("  eps=%-5s Percival defect %s | H-P3 = %s | -3 sum I^2 = %s | remainder %s | remainder/eps^6 = %s | (sum of mixed 6 I_a I_b for comparison: %s)" % (
                e, mp.nstr(r0, 3), mp.nstr(r1, 8), mp.nstr(-q, 8), mp.nstr(r2, 5), mp.nstr(r2/mp.mpf(e)**6, 6), mp.nstr(tot-q, 4)))
