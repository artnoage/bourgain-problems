"""Evidence for Lemma 1.4(i): smallest singular value (weighted space E) of 1+R_0(nu)V, R_0(nu)=(H_0-nu)^{-1},
for nu in the gap (0,1), and for some complex nu; sectors m=0..6."""
import numpy as np
from scipy.special import iv, kv
from lin import Lin
from rad import yuk_kernel

L = Lin(Rmax=22.0, p=16, hmax=1.0)
r, n = L.r, L.n


def ker(mu, m):
    if abs(np.imag(mu)) < 1e-14:
        return yuk_kernel(L.g, float(np.real(mu)), m)
    return L.g.kernel(iv(m, mu * r), kv(m, mu * r))


def smin(nu, m):
    a = np.sqrt(complex(1 - nu)); b = np.sqrt(complex(1 + nu))
    D = np.eye(2 * n) + L.block(ker(a, m), ker(b, m))
    return 1 / L.opnorm_inv(D)


print('nu       ' + ' '.join('   m=%d   ' % m for m in range(7)))
for nu in [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 0.999]:
    print('%6.3f ' % nu, ' '.join('%.3e' % smin(nu, m) for m in range(7)))
print('complex nu')
for nu in [0.2j, 0.5j, 1j, 2j, 0.3 + 0.3j, 0.6 + 0.2j, 0.9 + 0.1j, 1.0 + 0.3j, 1.5 + 0.5j, 0.5 + 1j]:
    print('%12s ' % str(nu), ' '.join('%.3e' % smin(nu, m) for m in range(7)))
