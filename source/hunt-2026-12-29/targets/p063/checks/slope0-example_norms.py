"""Illustration only (no proof value): lower bounds for
   delta_N = sup |Lambda(F,G,H)|, ||F||=||G||=||H||=1, F^ = 0 on (-N,N),
for finite-depth models of the slope-0 form on the circle, by alternating maximisation, compared with the best character
   sup_{|lam|>=N, mu} |int_E e(lam phi + mu y) dy|.
E = union of 2^K intervals I_j (generalised Cantor set with gaps g_k = c 2^-k r^k), phi constant on each I_j.
Model A: phi = sum eps_k theta^-k, theta = 5   (theta integer: (E3) fails in the limit)
Model B: the same with theta = 11/2              ((E3) holds in the limit; proof in AUDIT.md, test T2)
Model D: phi = sum 5^-k U_J (J the stage-k interval containing y), U_J independent uniform on [0,1]
         ((E3) holds almost surely in the limit; proof in AUDIT.md, test T0)
"""
import numpy as np, sys, time

rng = np.random.default_rng(7)


def cantor(K, r=0.9, tot=0.35):
    # component length at stage k: L_{k-1} = 2 L_k + g_k, gaps g_k = c 2^-k r^k, sum 2^{k-1} g_k = tot (as K->inf)
    c = 2 * tot * (1 - r) / r
    L = [1.0]
    ell = []
    for k in range(1, K + 1):
        g = c * 2.0**-k * r**k
        Lk = (L[-1] - g) / 2
        ell.append(L[-1] - Lk)
        L.append(Lk)
    return np.array(ell), L[-1]


def model(name, K):
    ell, w = cantor(K)
    eps = np.array([[(j >> (K - 1 - k)) & 1 for k in range(K)] for j in range(2**K)])
    y = eps @ ell
    if name == "A":
        b = 5.0 ** -np.arange(1, K + 1)
        phi = eps @ b
        top = 5.0**K
    elif name == "B":
        b = 5.5 ** -np.arange(1, K + 1)
        phi = eps @ b
        top = 5.5**K
    else:
        b = 5.0 ** -np.arange(1, K + 1)
        phi = np.zeros(2**K)
        for k in range(1, K + 1):
            tab = rng.random(size=2**k)
            phi += b[k - 1] * tab[np.arange(2**K) >> (K - k)]
        top = 5.0**K
    return y, w, phi, top


def run(name, K, P, Ns, iters=60, starts=3):
    y, w, phi, top = model(name, K)
    ph = np.round(phi * P).astype(int)
    yy = np.round(y * P).astype(int)
    ww = max(1, int(round(w * P)))
    freq = np.fft.fftfreq(P, 1.0 / P)
    # averaging operator (A G)(z) = int_0^w G(z+v) dv
    ker = np.zeros(P)
    ker[:ww] = 1.0 / P
    kh = np.conj(np.fft.fft(ker))
    A = lambda G: np.fft.ifft(np.fft.fft(G) * kh)
    At = lambda G: np.fft.ifft(np.fft.fft(G) * np.conj(kh))
    nrm = lambda F: np.sqrt(np.mean(np.abs(F) ** 2))
    phc = ph / P
    E = 2**K * ww / P

    def T(F, G):
        AG = A(G)
        out = np.zeros(P, complex)
        for a, b_ in zip(ph, yy):
            out += np.roll(F, -a) * np.roll(AG, -b_)
        return out

    def dualF(G, H):  # S(u) = int_E G(u+psi) H(u-phi)
        AG = A(G)
        out = np.zeros(P, complex)
        for a, b_ in zip(ph, yy):
            out += np.roll(AG, a - b_) * np.roll(H, a)
        return out

    def dualG(F, H):
        out = np.zeros(P, complex)
        for a, b_ in zip(ph, yy):
            out += np.roll(np.roll(F, -a) * H, b_)
        return At(out)

    print(f"model {name}, K={K}, P={P}, |E|={E:.3f}, trivial bound sqrt|E|={E**.5:.3f}, atom floor sqrt(max atom)={(E/2**K)**.5:.3f}, top={top:.0f}")
    sinc = np.sinc(freq * ww / P)
    for N in Ns:
        # best character: for lam in a sample of frequencies >= N maximise over mu by FFT
        lam = np.unique(np.concatenate([np.arange(N, min(4 * N, P // 2), max(1, N // 200)), [N]]))
        best = (0, 0, 0)
        for la in lam:
            v = np.zeros(P, complex)
            np.add.at(v, yy, np.exp(2j * np.pi * la * phc))
            B = np.abs(np.fft.fft(v)) * np.abs(sinc) * ww / P
            i = int(np.argmax(B))
            if B[i] > best[0]:
                best = (B[i], la, -freq[i])
        res = []
        xs = np.arange(P) / P
        for st in range(starts):
            if st == 0:
                F = np.exp(2j * np.pi * best[1] * xs)
                G = np.exp(2j * np.pi * best[2] * xs)
                F = F + 0.3 * (rng.normal(size=P) + 1j * rng.normal(size=P))
            else:
                F = rng.normal(size=P) + 1j * rng.normal(size=P)
                Fh = np.fft.fft(F)
                Fh[np.abs(freq) > 4 * N * st] = 0
                F = np.fft.ifft(Fh)
                G = np.ones(P) + 0.5 * rng.normal(size=P)
            Fh = np.fft.fft(F)
            Fh[np.abs(freq) < N] = 0
            F = np.fft.ifft(Fh)
            F /= nrm(F)
            G = G / nrm(G)
            val = 0
            for it in range(iters):
                t = T(F, G)
                H = np.conj(t)
                H /= nrm(H)
                g = np.conj(dualG(F, H))
                G = g / nrm(g)
                f = np.conj(dualF(G, H))
                fh = np.fft.fft(f)
                fh[np.abs(freq) < N] = 0
                f = np.fft.ifft(fh)
                new = nrm(f)
                F = f / new
                if it > 10 and new - val < 1e-5:
                    val = new
                    break
                val = new
            res.append(val)
        print(f"  N={N:6d}  best character {best[0]:.3f} (lam={best[1]}, mu={best[2]:.0f})   alternating max {max(res):.3f}  all starts {np.round(res,3)}", flush=True)


if __name__ == "__main__":
    t0 = time.time()
    K = int(sys.argv[1])
    for name in sys.argv[2]:
        top = {"A": 5.0, "B": 5.5, "D": 5.0}[name] ** K
        P = int(2 ** np.ceil(np.log2(4 * top)))
        Ns = [n for n in (1, 4, 16, 64, 256, 1024, 4096) if n < top]
        run(name, K, P, Ns)
        print(f"  time {time.time()-t0:.0f}s", flush=True)
