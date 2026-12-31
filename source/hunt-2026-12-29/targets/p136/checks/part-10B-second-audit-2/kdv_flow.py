# Independent sanity test of Theorem 2 (KdV, period 1): u_t=-u_xxx+6uu_x+eps d(f(x,u)) up to T0/eps.
# Monitored: squared gap lengths g_n^2/(8 pi n) of -d^2+u on period 2 (these are ~ I_n and are constant iff all actions are constant),
# with the weights n^3 and n^5 (p=3), and |u|_{H^3}.  Control: friction -eps*c*u, which is not Hamiltonian.
import numpy as np, sys
# 10 modes and dt*k_max^3 < pi: larger steps showed a time-stepping instability already for eps=0 (integrating factor resonance)
G = 32; x = np.arange(G)/G; k = 2*np.pi*np.fft.fftfreq(G, 1/G); mask = np.abs(np.fft.fftfreq(G, 1/G)) <= 10
lin = 1j*k**3                                    # -d^3 : -(ik)^3 = i k^3
def gaps(u, K=8, J=48):
    c = np.fft.fft(u)/G; n = np.arange(-J, J+1); d = n[:, None]-n[None, :]     # basis e^{i pi n x}, period 2
    V = np.where((d % 2 == 0) & (np.abs(d) < G), c[(d//2) % G], 0)
    ev = np.linalg.eigvalsh(np.diag((np.pi*n)**2.)+V)
    return ev[2:2*K+2:2]-ev[1:2*K+1:2]
A = lambda u: gaps(u)**2/(8*np.pi*np.arange(1, 9))
f = lambda u: 0.8*np.sin(u)*(1+.5*np.cos(2*np.pi*x))+0.1*u**2*np.sin(4*np.pi*x)+np.cos(2*np.pi*x)*u*0.7
def run(u0, eps, T, pert, dt):
    E = np.exp(lin*dt/2); E2 = E*E
    def N(U):
        u = np.fft.ifft(U).real
        if pert == 'ham': return mask*1j*k*np.fft.fft(3*u*u+eps*f(u))
        return mask*1j*k*np.fft.fft(3*u*u)-eps*2*U*(k != 0)
    U = np.fft.fft(u0); a0 = A(u0); n = np.arange(1, 9); m3 = m5 = mh = 0
    steps = int(round(T/dt)); ev = max(1, steps//300)
    for s in range(1, steps+1):
        a = dt*N(U); b = dt*N(E*(U+a/2)); c = dt*N(E*U+b/2); d = dt*N(E2*U+E*c)
        U = E2*U+(E2*a+2*E*(b+c)+d)/6
        if s % ev == 0 or s == steps:
            q = A(np.fft.ifft(U).real); m3 = max(m3, (n**3*np.abs(q-a0)).sum()); m5 = max(m5, (n**5*np.abs(q-a0)).sum())
            mh = max(mh, np.sqrt(((1+k**2+k**4+k**6)*np.abs(U/G)**2).sum()))
    return m3, m5, mh
u0 = 2.0*np.cos(2*np.pi*x+.3)-1.5*np.sin(4*np.pi*x)+0.8*np.cos(6*np.pi*x+1)
a0 = A(u0); n = np.arange(1, 9)
print('actions (approx.)', np.round(a0[:6], 5), ' sum n^3 I=%.4f  sum n^5 I=%.4f' % ((n**3*a0).sum(), (n**5*a0).sum()))
print('unperturbed, T=2: drift', run(u0, 0., 2., 'ham', 1e-5), flush=True)
T0 = 0.1
for eps in (0.4, 0.2, 0.1, 0.05):
    r = run(u0, eps, T0/eps, 'ham', 1e-5); q = run(u0, eps, T0/eps, 'fric', 1e-5)
    print('eps %.4f T=%5.2f  Hamiltonian: sum n^3|dI|=%.5f sum n^5|dI|=%.5f max|u|_H3=%.1f   friction control: %.5f' % (eps, T0/eps, *r, q[0]), flush=True)
