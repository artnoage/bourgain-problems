#!/usr/bin/env python3
"""First agent, Section 30.7, Step 2: numerical test (floating point, NOT a part of any proof) of the reduction to (30.12).
Full system i w' = dH/dwbar with H = Lambda + Z_4 + Z_6 + M P on six modes, P = lambda*g*Re z_k, k = (0,4,5 -> 1,2,6), and the reduced
system x' = d_p H, p' = -d_x H on N^perp with H from (30.12). The reduction is exact, so eps need not be small."""
import numpy as np
modes = np.array([0, 1, 2, 4, 5, 6]); kvec = np.array([-1, 1, 1, -1, -1, 1.0]); g = -1.0
D2 = np.array([[0 if a == b else 1/(a-b)**2 for b in modes] for a in modes], float)
def rk(f, y, h, n, every):
    out = [y.copy()]
    for i in range(n):
        k1 = f(y); k2 = f(y+h/2*k1); k3 = f(y+h/2*k2); k4 = f(y+h*k3); y = y+h/6*(k1+2*k2+2*k3+k4)
        if (i+1) % every == 0: out.append(y.copy())
    return np.array(out)
def run(lam, eps, tsig, z6=True, dt=2.5e-3):
    N = np.array([np.ones(6), modes, modes**2], float); Q, _ = np.linalg.qr(N.T); PH = np.eye(6)-Q@Q.T
    J0 = 1+0.1*modes-0.012*modes**2; assert (J0 > 0).all()
    mu0 = J0.sum(); eh = mu0**-0.25*eps; e1 = eps**2
    p0 = PH@np.array([.3, -.2, .1, .25, -.15, .05]); J = J0+p0; assert (J > .1).all()
    th = np.array([.4, 1.1, -.3, 2.0, .7, -1.2])
    w0 = eh*np.sqrt(J)*np.exp(-1j*th)
    def F(w):
        I = abs(w)**2; M = I.sum()
        dZ4 = (2*lam*M-lam*I)*w
        dZ6 = -(lam**2)/2*(2*I*(D2@I)+D2@(I**2))*w if z6 else 0*w
        z = np.conj(w[1])*np.conj(w[2])*np.conj(w[5])*w[0]*w[3]*w[4]
        P = lam*g*z.real
        # dP/dwbar_n = (lam g/2) * d(z+zbar)/dwbar_n
        dP = np.zeros(6, complex)
        for i in range(6):
            if kvec[i] > 0: dP[i] = lam*g/2*z/np.conj(w[i])
            else: dP[i] = lam*g/2*np.conj(z)/np.conj(w[i])
        return -1j*(modes**2*w+dZ4+dZ6+P*w+M*dP)
    T = tsig/(abs(lam)*eh**2); n = int(T/dt)//20*20; h = T/n
    W = rk(F, w0, h, n, n//20)
    def G(y):
        p, x = y[:6], y[6:]; J = J0+p
        gk = lam/2*(2*J*(D2@J)+D2@(J**2)) if z6 else 0*J
        pr = np.sqrt(np.prod(J)); c, s = np.cos(kvec@x), np.sin(kvec@x)
        dHp = p+eh**2*gk-e1**2*g*pr/(2*J)*c
        dHx = e1**2*g*pr*s*kvec
        sg = -lam*eh**2/(abs(lam)*eh**2)           # d sigma / d tau with tau = |lam| eh^2 t
        return sg*np.concatenate([PH@(-dHx), PH@dHp])
    Y = rk(G, np.concatenate([p0, PH@th]), tsig/4000, 4000, 200)
    dev = 0; mv = 0
    for w, y in zip(W, Y):
        Jf = abs(w)**2/eh**2; pf = Jf-J0
        ph = np.angle(np.conj(w[1])*np.conj(w[2])*np.conj(w[5])*w[0]*w[3]*w[4])
        dev = max(dev, abs(pf-y[:6]).max(), abs(np.exp(1j*ph)-np.exp(1j*(kvec@y[6:]))), abs(Jf.sum()-mu0))
        mv = max(mv, abs(y[:6]-p0).max())
    return dev, mv, Y[-1]
for lam in (1.0, -1.3):
    for eps in (0.9, 0.6):
        dev, mv, y1 = run(lam, eps, 12.0); _, _, y2 = run(lam, eps, 12.0, z6=False)
        print(f"lambda={lam:+.1f} eps={eps}: max deviation full/reduced = {dev:.1e}; the actions J moved by {mv:.3f}; effect of the term with k: {abs(y1-y2).max():.3f}")
dev, _, _ = run(1.0, 0.9, 12.0, dt=1.25e-3)
print(f"lambda=+1.0 eps=0.9 with half the time step in the full system: {dev:.1e} (an integration error of RK4 in the actions is of the order dt^5: factor 1/32)")
