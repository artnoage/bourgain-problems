"""driver for walkM (C program): coin strings, calls"""
import subprocess, mpmath as mp
import localdata as ld
Gam = [1, 1, -1, -1]
def coin_tau(tau):
    """C(tau)=exp(tau*J) C_0, J=[[0,-1],[1,0]] on the components N,S (real rotation): transversal to the wall for the coin of 8.2"""
    C = ld.C0.copy(); tau = mp.mpf(tau); c, s = mp.cos(tau), mp.sin(tau); D = C.copy()
    for k in range(4):
        D[2, k] = c*C[2, k]-s*C[3, k]; D[3, k] = s*C[2, k]+c*C[3, k]
    return D
def head(C, prec, nk, dig=None):
    dig = dig or mp.mp.dps
    L = ["%d %d" % (prec, nk)]
    for r in range(4):
        for c in range(4): z = mp.mpc(C[r, c]); L.append(mp.nstr(z.real, dig)+" "+mp.nstr(z.imag, dig))
    return L
def run(lines, quiet=True):
    p = subprocess.run(["./walkM"], input="\n".join(lines)+"\n", capture_output=True, text=True)
    if p.returncode: raise RuntimeError(p.stderr)
    if not quiet: print(p.stderr)
    out = p.stdout.split("\n"); vals = [l.split() for l in out if l.strip()]
    mats = []
    for i in range(0, len(vals), 16):
        M = mp.matrix(4, 4)
        for q in range(16): M[q//4, q % 4] = mp.mpc(vals[i+q][0], vals[i+q][1])
        mats.append(M)
    return mats
def Ms(C, slist, prec=280, nk=72, quiet=True):
    L = head(C, prec, nk)
    for s in slist:
        s = mp.mpc(s); L.append("M %s %s" % (mp.nstr(s.real, mp.mp.dps), mp.nstr(s.imag, mp.mp.dps)))
    return run(L, quiet)
