"""7.1(iii): D_k^{m_k} -> U_sigma, with 200 digits."""
import mpmath as mp
mp.mp.dps = 200
for lam, E0 in ((mp.mpf('0.1'), mp.mpf('2.05')), (mp.mpf('0.1'), mp.mpf('0.3')), (mp.mpf('0.01'), mp.mpf('-1.9')), (mp.mpf('0.4'), mp.mpf('2.3'))):
    t = -2 * lam
    U = lambda s: mp.matrix([[1, s], [0, 1]])
    Ap = mp.matrix([[E0 - lam, -1], [1, 0]]); Am = mp.matrix([[E0 + lam, -1], [1, 0]])
    inv = lambda B: mp.matrix([[B[1, 1], -B[0, 1]], [-B[1, 0], B[0, 0]]])
    print("lam", mp.nstr(lam, 3), "E0", mp.nstr(E0, 4), "traces", mp.nstr((Ap[0, 0] + Ap[1, 1]), 5), mp.nstr((inv(Ap) * Am * inv(Ap))[0, 0] + (inv(Ap) * Am * inv(Ap))[1, 1], 5))
    B = [Ap]
    for k in range(9): B.append(B[-1] * U(t) * inv(B[-1]))
    sig = mp.mpf('0.7321')
    out = []
    for k in range(0, 7):
        ck = B[k][1, 0]; eps = -2 * t ** 2 * ck
        if abs(eps) < mp.mpf(10) ** (-60): break
        D = U(-t) * B[k + 2]; m = int(mp.floor(sig / eps))
        if m == 0: continue
        P = D ** m if m > 0 else inv(D) ** (-m)
        out.append((k, mp.nstr(mp.mnorm(P - U(sig), 1), 4)))
    print("   |D_k^m_k - U_sigma|:", out)
