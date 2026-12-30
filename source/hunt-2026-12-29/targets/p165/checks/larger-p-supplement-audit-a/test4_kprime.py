"""
Test 4 (illustration for K'): as test 3 (linearised difference equation, p=7), but the control
 +i theta_0 b_flat conj(P_{<=4N1} w) acts only where theta_0=1, i.e. outside [-2R0,2R0].
Prints sup norms of ||w||_2, inside |x|<=2R0 and outside, and  int sup_{|x|<=2R0}|b| dt.
"""
import numpy as np, sys, time
rng = np.random.default_rng(3)
p, L, n = 7, 4, 4096
x = 2*np.pi*L*np.arange(n)/n; dx = 2*np.pi*L/n
xc = (x+np.pi*L) % (2*np.pi*L)-np.pi*L
q = np.fft.fftfreq(n, d=1.0/n)/L; F = np.fft.fft; iF = np.fft.ifft; jap = np.sqrt(1+q**2)
def gff():
    g = rng.normal(size=n)+1j*rng.normal(size=n); g[np.abs(q) > 200] = 0
    return iF(g/jap)*n/np.sqrt(2*np.pi*L)
pot = lambda f: np.sum(abs(f)**(p+1))*dx/(p+1)
phi = gff()*0.3; Vp = pot(phi)
for it in range(6000):
    prop = np.sqrt(1-0.12**2)*phi+0.12*gff(); Vn = pot(prop)
    if np.log(rng.random()) < Vp-Vn: phi, Vp = prop, Vn
def sm(z):
    a = np.where(z > 0, np.exp(-1/np.maximum(z, 1e-9)), 0.0); b = np.where(z < 1, np.exp(-1/np.maximum(1-z, 1e-9)), 0.0)
    return a/(a+b)
rhosym = lambda xi: 1-sm((abs(xi)-1)*8)
R0 = 1.5
th0 = sm((abs(xc)-R0)/R0)
N1 = 16
cases = [("none", None), ("everywhere", np.ones(n)), ("outside", th0)]
s1, s4 = rhosym(q/N1), rhosym(q/(4*N1))
dt = 2.5e-5; T = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
E1 = np.exp(-1j*q**2*dt/2); E2 = E1**2
def rhs(uh, whs):
    u = iF(uh); m = abs(u)**2; b = 3*m**2*u**2; bh = F(b); bfl = iF(bh*s1); out = []
    for wh, (nm, c) in zip(whs, cases):
        w = iF(wh); r = -1j*(4*m**3*w+b*np.conj(w))
        if c is not None: r = r+1j*c*bfl*np.conj(iF(wh*s4))
        out.append(F(r))
    return F(-1j*m**3*u), out
w0 = iF(np.where(abs(q) < 6, 1, 0)*(rng.normal(size=n)+1j*rng.normal(size=n))); w0 /= np.sqrt(np.sum(abs(w0)**2)*dx)
uh = F(phi); whs = [F(w0) for _ in cases]; ins = abs(xc) <= 2*R0; ii = 0; ia = 0; nt = int(round(T/dt))
for it in range(nt+1):
    if it % (nt//12) == 0:
        out = []
        for wh in whs:
            w = iF(wh); out += [np.sqrt(np.sum(abs(w)**2)*dx), np.sqrt(np.sum(abs(w[ins])**2)*dx)]
        print("t=%.3f int sup|b| all/in = %.1f/%.1f " % (it*dt, ia, ii), " ".join("%s: %.3f (in %.3f)" % (cases[j][0], out[2*j], out[2*j+1]) for j in range(3)), flush=True)
        if it == nt: break
    au = abs(iF(uh)); ii += 3*au[ins].max()**6*dt; ia += 3*au.max()**6*dt
    a1, b1 = rhs(uh, whs); a2, b2 = rhs(E1*(uh+dt/2*a1), [E1*(w+dt/2*k) for w, k in zip(whs, b1)])
    a3, b3 = rhs(E1*uh+dt/2*a2, [E1*w+dt/2*k for w, k in zip(whs, b2)]); a4, b4 = rhs(E2*uh+dt*E1*a3, [E2*w+dt*E1*k for w, k in zip(whs, b3)])
    uh = E2*uh+dt/6*(E2*a1+2*E1*(a2+a3)+a4)
    whs = [E2*w+dt/6*(E2*k1+2*E1*(k2+k3)+k4) for w, k1, k2, k3, k4 in zip(whs, b1, b2, b3, b4)]
