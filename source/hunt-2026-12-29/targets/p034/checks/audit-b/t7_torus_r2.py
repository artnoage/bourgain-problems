"""Second derivation, r = j = 2, letters on the torus (any quasi-independent E after Lemma 6).
 u_xv = eps_xv y_v,  F1_x = prod_v (1 + i Re u_xv / sqrt d),  F2_x = prod_v (1 + i Im u_xv / sqrt d),
 psi_x = (2e)^(-1/2) (Im F1_x + i Im F2_x).
 Claims: |psi_x| <= 1 ; E[conj(u_xv) psi_x] = (2e)^(-1/2)/sqrt d exactly ; |E[y^b prod psi_x^(+-)]| <= C m/sqrt d for b != 0 ;
 E prod psi_x^(+-) = O_m(delta_1 + 1/d).  Exact integration on grids (degree in each y_v is at most m)."""
import numpy as np, itertools
def run(d, epsm, M, m_max=3):
    # epsm: rows x, columns v (all x have the same neighbourhood of size d)
    pts = np.exp(2j*np.pi*np.array(list(itertools.product(range(M), repeat=d)))/M)
    U = [pts*e for e in epsm]
    s = np.sqrt(d); c = (2*np.e)**-.5
    psi = [c*(np.prod(1+1j*u.real/s, axis=1).imag+1j*np.prod(1+1j*u.imag/s, axis=1).imag) for u in U]
    print("d=%d" % d, "max|psi|=%.4f" % max(np.abs(p).max() for p in psi),
          "E[conj u psi]*sqrt(d)*(2e)^.5 =", np.round([(np.conj(U[0][:, v])*psi[0]).mean()*s/c for v in range(d)], 12)[:3])
    G = np.array(epsm) @ np.conj(np.array(epsm)).T/d
    off = np.abs(G-np.diag(np.diag(G))).max()
    w0 = w1 = 0
    for m in range(1, m_max+1):
        for I in itertools.combinations(range(len(epsm)), m):
            for sg in itertools.product((0, 1), repeat=m):
                f = np.ones(len(pts), complex)
                for x, t in zip(I, sg): f = f*(np.conj(psi[x]) if t else psi[x])
                F = np.fft.fftn(f.reshape((M,)*d))/M**d
                w0 = max(w0, abs(F.flat[0])); F.flat[0] = 0; w1 = max(w1, np.abs(F).max())
    print("   delta_1=%.3f  max over b=0: %.4f   max over b!=0: %.4f   (1/sqrt d = %.3f)" % (off, w0, w1, 1/s))
rng = np.random.default_rng(1)
H2 = np.array([[1, 1], [1, -1]]); H4 = np.kron(H2, H2)
F3 = np.exp(2j*np.pi*np.outer(range(3), range(3))/3); F5 = np.exp(2j*np.pi*np.outer(range(5), range(5))/5)
F6 = np.exp(2j*np.pi*np.outer(range(6), range(6))/6)
run(2, H2, 8, 2); run(3, F3, 8); run(4, H4, 8); run(5, F5[:4], 7); run(6, F6[:3], 7)
run(5, np.exp(2j*np.pi*rng.random((3, 5))), 7)
