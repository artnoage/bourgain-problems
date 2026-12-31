"""Hard case for 'no gradient structure of omega is needed': double resonance omega(c)=0, A not symmetric.
w = A (I - c), c = (1/2,1/2), A = [[1,b],[-b,1]] (<Ah,h> = |h|^2, so (H2) holds for every b),
F = 2 Re( al z1 + be z2 + ga z1 z2 + ka z1 conj(z2) ),  X_n = -i dF/d conj(z_n).
In the inner variables y = (I-c)/sqrt(eps), s = sqrt(eps) t one has theta_ss = -A grad V(theta)+..., which is not Hamiltonian if b != 0,
so |y| can grow; Theorem 1 says that sqrt(eps)*|y| -> 0 for s <= T0/sqrt(eps), i.e. growth slower than linear."""
import numpy as np
al, be, ga, ka = 0.6*np.exp(0.3j), 0.5*np.exp(-1.1j), 0.7*np.exp(0.9j), 0.8*np.exp(2.0j)
def run(b, eps, z1, z2, T, dt=0.03):
    def f(z1, z2):
        J1, J2 = abs(z1)**2-.5, abs(z2)**2-.5
        c1, c2 = np.conj(z1), np.conj(z2)
        return (-1j*(J1+b*J2)*z1-1j*eps*(np.conj(al)+np.conj(ga)*c2+np.conj(ka)*z2),
                -1j*(J2-b*J1)*z2-1j*eps*(np.conj(be)+np.conj(ga)*c1+ka*z1))
    n = int(np.ceil(T/dt)); dt = T/n
    I10, I20 = abs(z1)**2, abs(z2)**2; best = np.zeros(z1.shape)
    for _ in range(n):
        a = f(z1, z2); p = f(z1+dt/2*a[0], z2+dt/2*a[1]); c = f(z1+dt/2*p[0], z2+dt/2*p[1]); d = f(z1+dt*c[0], z2+dt*c[1])
        z1 = z1+dt/6*(a[0]+2*p[0]+2*c[0]+d[0]); z2 = z2+dt/6*(a[1]+2*p[1]+2*c[1]+d[1])
        best = np.maximum(best, abs(abs(z1)**2-I10)+abs(abs(z2)**2-I20))
    return best
rng = np.random.default_rng(1)
def data(eps, m):
    y = rng.uniform(-3, 3, (2, m))*np.sqrt(eps); I = np.clip(.5+y, 0, None)
    J = rng.uniform(0, 1, (2, m)); I = np.concatenate([I, J], axis=1)
    th = rng.uniform(0, 2*np.pi, I.shape); z = np.sqrt(I)*np.exp(-1j*th); return z[0], z[1]
for b in (0.0, 2.0, 5.0):
    print('b = %g' % b)
    for eps in (0.04, 0.01, 0.0025, 0.000625):
        z1, z2 = data(eps, 1500); r = run(b, eps, z1, z2, 1/eps)
        print('   eps %.6f  sup |I(t)-I(0)|_1 = %.4f   (/sqrt(eps): %.2f)' % (eps, r.max(), r.max()/np.sqrt(eps)), flush=True)
