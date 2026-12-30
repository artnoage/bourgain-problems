"""
Test 3 (illustration of Step 3 (e),(f)): linearised difference equation along a Gibbs-like solution, p=7,
   w_t = i w_xx - i (a w + b conj(w)) + [ i b_flat conj(P_{<=4N1} w) ]     (control in brackets, eta=1)
u solves NLS on T_L with data sampled (pCN) from mu_L.  Growth of ||w||_2 with and without the control,
and the cost  sup_t ||(1-dxx)^{k/2} (b_flat conj(P w))||_2 / sup ||w||_2.
"""
import numpy as np, sys, time
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
p = 7
L = 4
n = 4096
x = 2*np.pi*L*np.arange(n)/n
dx = 2*np.pi*L/n
q = np.fft.fftfreq(n, d=1.0/n)/L
F = np.fft.fft; iF = np.fft.ifft
jap = np.sqrt(1+q**2)
def gff():
    g = (rng.normal(size=n)+1j*rng.normal(size=n))
    g[np.abs(q) > 200] = 0
    return iF(g/jap)*n/np.sqrt(2*np.pi*L)
pot = lambda f: np.sum(abs(f)**(p+1))*dx/(p+1)
phi = gff()*0.3; Vp = pot(phi); acc = 0
nst = 6000
for it in range(nst):
    beta = 0.12
    prop = np.sqrt(1-beta**2)*phi+beta*gff(); Vn = pot(prop)
    if np.log(rng.random()) < Vp-Vn:
        phi, Vp = prop, Vn; acc += 1
print("pCN acceptance", acc/nst, "max|phi|", abs(phi).max(), "mean|phi|^2", np.mean(abs(phi)**2))
amp = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
phi = amp*phi
def smoothstep(z):
    a = np.where(z > 0, np.exp(-1/np.maximum(z, 1e-9)), 0.0); b = np.where(z < 1, np.exp(-1/np.maximum(1-z, 1e-9)), 0.0)
    return a/(a+b)
def rhosym(xi): return 1-smoothstep((abs(xi)-1)*8)
Ns = [None, 4, 8, 16, 32, 64]
syms = [None if N is None else (rhosym(q/N), rhosym(q/(4*N))) for N in Ns]
dt = 2.5e-5
T = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
E1 = np.exp(-1j*q**2*dt/2); E2 = E1**2
def nonlin(uh, whs):
    u = iF(uh)
    m = abs(u)**2
    Nu = F(-1j*m**3*u)
    a = 4*m**3; b = 3*m**2*u**2
    bh = F(b)
    out = []
    for wh, s in zip(whs, syms):
        w = iF(wh)
        r = -1j*(a*w+b*np.conj(w))
        if s is not None:
            bfl = iF(bh*s[0]); wl = iF(wh*s[1])
            r = r+1j*bfl*np.conj(wl)
        out.append(F(r))
    return Nu, out
w0 = iF(np.where(abs(q) < 6, 1, 0)*(rng.normal(size=n)+1j*rng.normal(size=n)))
w0 = w0/np.sqrt(np.sum(abs(w0)**2)*dx)
uh = F(phi); whs = [F(w0) for _ in Ns]
nt = int(round(T/dt)); H0 = None
def ham(uh):
    u = iF(uh); return 0.5*np.sum(q**2*abs(uh)**2)*dx/n+pot(u)
H0 = ham(uh); t0 = time.time()
supb = 0; intb = 0; hist = []
for it in range(nt+1):
    if it % (nt//20) == 0:
        norms = [np.sqrt(np.sum(abs(iF(wh))**2)*dx) for wh in whs]
        u = iF(uh)
        costs = []
        for wh, s in zip(whs, syms):
            if s is None: costs.append(0); continue
            bfl = iF(F(3*abs(u)**4*u**2)*s[0]); wl = iF(wh*s[1]); c = F(bfl*np.conj(wl))
            costs.append(np.sqrt(np.sum((1+q**2)*abs(c)**2)*dx/n))
        hist.append((it*dt, norms))
        print("t=%.3f  max|u|=%.2f  int sup|b|=%.1f " % (it*dt, abs(u).max(), intb), " ||w||:", " ".join("%10.3e" % z for z in norms), "| cost k=1:", " ".join("%8.1e" % z for z in costs))
        if it == nt: break
    intb += 3*np.max(abs(iF(uh)))**6*dt
    k1u, k1w = nonlin(uh, whs)
    u2 = E1*(uh+dt/2*k1u); w2 = [E1*(wh+dt/2*k) for wh, k in zip(whs, k1w)]
    k2u, k2w = nonlin(u2, w2)
    u3 = E1*uh+dt/2*k2u; w3 = [E1*wh+dt/2*k for wh, k in zip(whs, k2w)]
    k3u, k3w = nonlin(u3, w3)
    u4 = E2*uh+dt*E1*k3u; w4 = [E2*wh+dt*E1*k for wh, k in zip(whs, k3w)]
    k4u, k4w = nonlin(u4, w4)
    uh = E2*uh+dt/6*(E2*k1u+2*E1*(k2u+k3u)+k4u)
    whs = [E2*wh+dt/6*(E2*a+2*E1*(b+c)+d) for wh, a, b, c, d in zip(whs, k1w, k2w, k3w, k4w)]
print("N1 values", Ns, "energy drift", ham(uh)/H0-1, "time", time.time()-t0)
