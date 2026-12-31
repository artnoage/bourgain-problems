# Sanity test of Theorem 3: perturbed BO up to T0/eps, drift of the actions gamma_n (weight n^{2p-1}, p=3 => n^5; and weight n).
# Control: a non-Hamiltonian perturbation eps*( -u + mean ) must give O(1) drift.  Also: sign convention of the Hilbert transform.
import numpy as np
G = 128; xs = 2*np.pi*np.arange(G)/G; k = np.fft.fftfreq(G, 1/G); mask = np.abs(k) < G/3
sym = 1j*np.sign(k)*k**2                       # H d_x^2 with H = -i sign(n)
def gammas(u, J=60, K=16):
    c = np.fft.fft(u)/G; n = np.arange(J)
    d = n[:, None]-n[None, :]
    T = np.where(np.abs(d) < G/2, c[d % G], 0)
    lam = np.linalg.eigvalsh(np.diag(n.astype(float))-T)
    return np.diff(lam)[:K]-1
def run(u0, eps, T, pert, dt=1.0e-3, sgn=1):
    E = np.exp(sgn*sym*dt/2); E2 = E*E
    def N(U):
        u = np.real(np.fft.ifft(U))
        if pert == 'ham':
            f = np.sin(u)*(1+.5*np.cos(xs))+0.5*u**2*np.sin(2*xs)+np.cos(xs)*u
            return mask*(1j*k*np.fft.fft(-u*u+eps*f))
        if pert == 'none':
            return mask*(1j*k*np.fft.fft(-u*u))
        return mask*(1j*k*np.fft.fft(-u*u))+eps*(-0.3*U*(k != 0))
    U = np.fft.fft(u0); g0 = gammas(u0); n = np.arange(1, 17); mx1 = mx5 = 0
    steps = int(round(T/dt)); every = max(1, steps//400)
    for s in range(1, steps+1):
        a = dt*N(U); b = dt*N(E*(U+a/2)); c = dt*N(E*U+b/2); d = dt*N(E2*U+E*c)
        U = E2*U+(E2*a+2*E*(b+c)+d)/6
        if s % every == 0:
            g = gammas(np.real(np.fft.ifft(U)))
            mx1 = max(mx1, np.sum(n*np.abs(g-g0))); mx5 = max(mx5, np.sum(n**5.*np.abs(g-g0)))
    return mx1, mx5, np.sum(n*g0), np.sum(n**5.*g0)
u0 = 0.8*np.cos(xs+.3)-0.5*np.sin(2*xs)+0.25*np.cos(3*xs+1)
print('gammas', np.round(gammas(u0)[:6], 4))
print('unperturbed, T=5, H=-i sign(n): drift', run(u0, 0, 5, 'none')[:2], '; opposite sign of H: drift', run(u0, 0, 5, 'none', sgn=-1)[:2])
T0 = 1.0
for eps in (0.2, 0.1, 0.05, 0.025, 0.0125):
    r = run(u0, eps, T0/eps, 'ham'); q = run(u0, eps, T0/eps, 'fric')
    print('eps %.4f  T=%5.1f  Hamiltonian: sum n|dI|=%.4f sum n^5|dI|=%.3f   friction control: %.4f  (sum n I=%.3f, sum n^5 I=%.2f)' % (eps, T0/eps, r[0], r[1], q[0], r[2], r[3]))
