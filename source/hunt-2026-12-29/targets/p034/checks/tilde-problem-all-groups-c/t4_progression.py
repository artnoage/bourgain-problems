"""(f) Where do (T)/(S) fail for progressions?  Gamma = Z, F = {1,...,L}.
nu = sigma * kappa, sigma = mean of N random unit masses, kappa = Fejer-type kernel with spectrum in [-4L,4L].
p = sum_i  e(K x) J(x - y_i) u_i, J = Jackson kernel of degree < L/2, J(0)=1:  spectrum in [1,L], ||p|| ~ 1, int p dnu ~ large,
although |nu^| <= delta off 0.  (floating point illustration, not a proof)
"""
import numpy as np
rng = np.random.default_rng(7)
def run(logM, logL, N):
    M = 1 << logM; L = 1 << logL
    r = rng.choice(M, size=N, replace=False); r.sort()
    gap = np.min(np.diff(np.concatenate([r, [r[0]+M]])))/M
    s = np.zeros(M); s[r] = 1.0/N
    shat = np.fft.fft(s)                                   # sigma^(k), k mod M
    k = np.fft.fftfreq(M, 1.0/M)
    kap = np.clip(1-np.abs(k)/(4*L), 0, None)              # kappa^(k): Fejer kernel, >= 3/4 on [-L,L]
    nuhat = shat*kap
    delta = np.abs(nuhat[1:]).max()
    # Jackson kernel: square of Fejer kernel of degree L/4, normalised to J(0)=1
    m = L//4
    f = np.zeros(M); kk = np.arange(-m+1, m)
    f[kk % M] = 1-np.abs(kk)/m
    fej = np.real(np.fft.fft(f)); fej /= fej[0]
    J = fej**2
    Jhat = np.real(np.fft.ifft(J))                          # coefficients of J, supported in |k| < 2m = L/2
    K = L//2
    # u_i = conj e(K y_i) so that p(y_i) ~ 1
    a = np.zeros(M, complex); a[r] = np.exp(-2j*np.pi*((K*r) % M)/M)
    ph = np.fft.ifft(a)*M*0  # placeholder to keep memory simple
    # p(x) = e(Kx) * sum_i u_i' J(x-y_i), with u_i' = conj e(K y_i)
    conv = np.fft.ifft(np.fft.fft(a)*np.fft.fft(J))
    x = np.arange(M)
    p = np.exp(2j*np.pi*((K*x) % M)/M)*conv
    phat = np.fft.fft(p)/M
    kidx = np.fft.fftfreq(M, 1.0/M)
    leak = np.abs(phat[(kidx < 1) | (kidx > L)]).max()
    sup = np.abs(p).max()                                   # sup on a grid with M >= 4L points (error factor <= 1/cos(pi L/M))
    supb = sup/np.cos(np.pi*(L/2)/M)
    val = np.sum(phat*np.conj(nuhat))                        # int p dnu = sum p^(k) nu^(-k), nu real => nu^(-k)=conj nu^(k)
    print("L=2^%d N=%d min gap*L=%.1f  max_{k!=0}|nu^(k)|=%.3f  ||p||<=%.3f  |int p dnu|/||p|| >= %.3f  coefficient leak outside [1,L]: %.1e"
          % (logL, N, gap*L, delta, supb, abs(val)/supb, leak))
for logM, logL, N in [(18, 15, 40), (20, 17, 80), (22, 19, 150), (24, 21, 300), (25, 22, 500)]:
    run(logM, logL, N)
print("compare: a Sidon set with constant S has |int p dnu| <= S*delta*||p||; independent sets: S bounded.")
