"""Test of the second proof of (b'): backward induction (audit, Section 'second derivation').
Three levels with weights S[0]>=S[1]>=S[2], final level with beta=1.  a = z_k o Phi_0 o Phi_1 o Phi_2 - z_k in the
variables of the final level.  Claim: sum_lambda V_k(lambda)^s |a_lambda|^s e^{s|lambda|/2} <= (19/s) sum f_i,
V_k = max(beta_{0,k}^{-1}, max_{j in supp} (I_k/I_j)^{1/2}); also A_0 <= sum f_i."""
import math, random
import test_norm as T   # runs its own test first (short)
rng = random.Random(99)
T.rng.seed(99)
print("---- backward induction test")
for s in (1.0, 0.5, 0.1):
    wa = wb = 0.0
    for trial in range(40):
        N = 2
        S, lI = T.data(N, 3)
        S.append([0.0] * N)
        vs = (1 - math.exp(-s)) ** (1 / s) * 0.5
        rho = 0.3
        fs = [s / 100 * rng.uniform(0.2, 1) for _ in range(3)]
        A = {('z', k): {} for k in range(N)}
        for n in range(3):
            u = T.ru(N, fs[n], 0.75, S[n], lI, s)
            B = {}
            for x, ser in A.items():
                c = T.add(u[x], T.compose(ser, u, N, vs)) if ser else dict(u[x])
                B[x] = {mu: v * rho ** sum(mu[1]) for mu, v in c.items() if abs(v) > 1e-300}
            A = B
        for (kind, k), ser in A.items():
            absn = sum(abs(c) ** s * T.w(mu, 0.5, S[3], s) for mu, c in ser.items())
            wa = max(wa, math.exp(-s * S[0][k]) * absn / sum(fs))
            rel = sum(T.V(mu, k, lI, S[3], S[0], s) * abs(c) ** s * T.w(mu, 0.5, S[3], s) for mu, c in ser.items())
            wb = max(wb, rel / (19 / s * sum(fs)))
    print(f"s={s}: A_0/sum f = {wa:.3f} (<=1),  (A_0+B_0 part)/bound = {wb:.4f} (<=1)")
