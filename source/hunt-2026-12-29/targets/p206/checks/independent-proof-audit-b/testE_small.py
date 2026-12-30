# Test E: small algebraic checks used in the second derivations.
# E1: determinant of the real-linear system conj(u) D + u S_{d,alpha} D = -R for the pattern alpha of cot1
# E2: identity  int (1-|F|^2) d arg F = 2 pi wind F  for F in V(T) (finite sign sequences)
# E3: int F^2 real for F in V
import numpy as np, itertools
rng = np.random.default_rng(3)


# E1: matrix of the system (1.5): -2i s_j D_j + (2/K) u_j h_j sum_l conj(h_l) D_l = -R_j,
#     det = (-2i)^K (i/K) Theta prod_{j!=0} sin w_j ; and the direct definition conj(u)D + u S_{d,alpha} D
worst=0; worst2=0
for K in (5,7,11,13):
    for _ in range(200):
        w=rng.uniform(0,2*np.pi,K); u=np.exp(1j*w); s_=np.sin(w); h=np.exp(2j*np.pi*np.arange(K)/K)
        A=np.diag(-2j*s_)+(2/K)*np.outer(u*h,np.conj(h))
        Th=np.cos(w[0])+s_[0]*np.sum(1/np.tan(w[1:]))
        d1=np.linalg.det(A); d2=(-2j)**K*(1j/K)*Th*np.prod(s_[1:])
        worst=max(worst,abs(d1-d2)/max(1e-300,np.prod(np.linalg.norm(A,axis=1))))
        alpha=-np.ones(K); alpha[1]=1
        k_al=np.array([np.mean(alpha*np.exp(-2j*np.pi*np.arange(K)*j/K)) for j in range(K)])
        S=np.array([[k_al[(l-j)%K] for l in range(K)] for j in range(K)])
        A2=np.diag(np.conj(u))+np.diag(u)@S
        worst2=max(worst2,np.abs(A-A2).max())
print("E1: relative error of the determinant formula %.1e ; matrix (1.5) against the definition %.1e"%(worst,worst2))
# --- E2/E3: random elements of V(T) with winding number w, |F| not constant
def in_V(n_modes, M, w):
    # F = sum S(n)-symmetric coefficients: conj F has coefficients S(n) F^(n), i.e. conj(F^(-n)) = S(n) F^(n)
    # choose F^(n) free for n>0, F^(-n) = S(n) conj(F^(n)); F^(0) = real or imaginary
    t = np.arange(M)/M
    F = np.zeros(M, complex)
    c0 = rng.normal()
    s0 = rng.choice([1,-1])
    F += c0 if s0 == 1 else 1j*c0
    for n in range(1, n_modes+1):
        a = (rng.normal()+1j*rng.normal())/n
        s = rng.choice([1,-1])
        F += a*np.exp(2j*np.pi*n*t) + s*np.conj(a)*np.exp(-2j*np.pi*n*t)
    return F
M = 4096
n = np.fft.fftfreq(M, 1/M)
mx = [0,0,0]
found = {}
for trial in range(4000):
    F = in_V(6, M, 0)
    if np.abs(F).min() < 0.15: continue
    dF = np.fft.ifft(2j*np.pi*n*np.fft.fft(F))
    darg = np.imag(dF/F)/M
    wind = np.sum(darg)/(2*np.pi)
    lhs = np.sum(np.abs(F)**2*darg)
    I = np.sum((1-np.abs(F)**2)*darg)
    e1 = abs(lhs); e2 = abs(I-2*np.pi*round(wind)); e3 = abs(np.imag(np.mean(F**2)))
    mx = [max(mx[0],e1), max(mx[1],e2), max(mx[2],e3)]
    found[round(wind)] = found.get(round(wind),0)+1
print("E2/E3: int|F|^2 d arg F, int(1-|F|^2)darg F - 2 pi wind, Im int F^2:", ["%.2e"%x for x in mx], "windings found", found)
