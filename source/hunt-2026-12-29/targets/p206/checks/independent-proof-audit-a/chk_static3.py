"""One type alone (Lemma 4.1 must fail): b_j = c_j sin^2 w_j, sum c_j = 0, is an exact kernel direction for cot1.
The hat-function basis contains sin^2 only up to interpolation error, so the corresponding K-1 eigenvalues of the
discretised form must tend to 0 like D^-4.  Compare D = 8, 16, 32, 64; then evaluate the exact direction itself."""
from chk_static import *
K = 5; fl = [Dens(flat) for _ in range(K)]
for D in (8, 16, 32, 64):
    mu, corr = run(K, fl, 20., D, 200000, 'uniform, cot1 only', use=('cot1',), verbose=False)
    print('D=%2d  eigenvalues %s   mu_2*D^4 = %.3g' % (D, ' '.join('%.3g' % x for x in mu[:7]), mu[1]*D**4), flush=True)
rng = np.random.default_rng(5)
W = rng.random((200000, K))*TP; X = 1/np.tan(W); X[:, 0] = -X[:, 1:].sum(1); W[:, 0] = np.arctan2(1, X[:, 0])
c = np.array([1., -2., .5, 1.5, -1.]); E = 1+X**2
print('exact direction c_j sin^2 w_j, sum c = %g: max |sum_j E_j b_j|/sum_j E_j = %.2g' % (c.sum(), np.abs((E*np.sin(W)**2*c).sum(1)/E.sum(1)).max()))
