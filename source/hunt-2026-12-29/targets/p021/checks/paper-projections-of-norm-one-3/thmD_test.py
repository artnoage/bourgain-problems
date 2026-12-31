# Numerical test of Theorem D (first part) for finite Blaschke products theta of degree r with theta(0)=0.
# E_nu(u|theta)(zeta) = sum_i u(z_i)|g(z_i)|^2/|theta'(z_i)| / sum_i |g(z_i)|^2/|theta'(z_i)|, theta(z_i)=theta(zeta).
import numpy as np
rng = np.random.default_rng(1)
M = 1024
zeta = np.exp(2j*np.pi*np.arange(M)/M)

def blaschke(zeros):
    num = np.poly1d([1.0+0j]); den = np.poly1d([1.0+0j])
    for a in zeros:
        num = num*np.poly1d([1, -a]); den = den*np.poly1d([-np.conj(a), 1])
    return num, den

def test(zeros, coeffs, label, bad=False):
    """theta = B(zeros), zeros[0]=0; g = sum c_j k_j, a basis of H^2 minus theta H^2: 1/(1-conj(a_j) z), times common denominator"""
    num, den = blaschke(zeros)
    r = len(zeros)
    # K_theta = { p(z)/prod(1-conj(a_j)z) : deg p < r }
    p = np.poly1d(coeffs)            # deg < r  (deg = r if bad)
    gfun = lambda z: p(z)/den(z)
    nrm = np.sqrt(np.mean(np.abs(gfun(zeta))**2))
    zin = [w for w in p.roots if abs(w) < 1-1e-9]
    F = lambda z: np.prod([(z-w)/(1-np.conj(w)*z) for w in zin], axis=0) if zin else np.ones_like(z)
    dth = lambda z: np.abs(sum((1-abs(a)**2)/np.abs(z-a)**2 for a in zeros))
    # preimages
    th = num(zeta)/den(zeta)
    pre = np.array([(num - t*den).roots for t in th])      # M x r
    w = np.abs(gfun(pre)/nrm)**2/dth(pre)
    mass = w.sum(1)
    def P(h):
        return F(zeta)*(np.conj(F(pre))*h(pre)*w).sum(1)/mass
    neg = 0; idem = 0; contr = -9
    for n in range(0, 9):
        Ph = P(lambda z: z**n)
        c = np.fft.fft(Ph)/M
        neg = max(neg, np.max(np.abs(c[M//2:])))
        cc = c[:M//2]
        Ph2 = P(lambda z: np.polyval(cc[:200][::-1], z))
        idem = max(idem, np.max(np.abs(Ph2-Ph)))
    for _ in range(40):
        c = rng.normal(size=9)+1j*rng.normal(size=9)
        f = lambda z: np.polyval(c, z)
        contr = max(contr, np.max(np.abs(P(f)))/np.max(np.abs(f(np.exp(2j*np.pi*np.arange(8*M)/(8*M))))))
    print(f"{label:46s} |zeros of g in D|={len(zin)}  nu(theta-image)=m: {np.max(np.abs(mass-1)):.1e}  neg.coeff {neg:.1e}  P^2-P {idem:.1e}  max ratio {contr:.3f}")

test([0, 0], [0.7, 1.0], "theta=z^2, g=1+0.7z (outer)")
test([0, 0], [1.0, 1.0], "theta=z^2, g=1+z (zero on T)")
test([0, 0], [1.0, 0.4+0.2j], "theta=z^2, g=z+0.4+0.2i (inner factor)")
test([0, 0], [1.0, 0.0], "theta=z^2, g=z")
test([0, 0.5+0.2j], [1.0, -0.3j], "theta=z*b_a, g with a zero in D")
test([0, 0.5+0.2j], [0.2, 1.0], "theta=z*b_a, g outer")
test([0, 0.5, -0.3j], [1.0, 0.1, 0.3], "degree 3, g with two zeros in D")
test([0, 0.5, -0.3j], [0.3, 1.0, 1.4j], "degree 3")
print("-- g not orthogonal to theta H^2 (must fail):")
test([0, 0], [0.5, 0.7, 1.0], "theta=z^2, g=1+0.7z+0.5z^2")
test([0, 0.5+0.2j], [0.4, 0.2, 1.0], "theta=z*b_a, numerator of degree 2")
