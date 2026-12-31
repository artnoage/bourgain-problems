#!/usr/bin/env python3
"""t5: is "tau small" needed in Lemma 7 (b)?  Two consecutive letters e1=b, e2=a of the scale tau (sets S_tau of t3).
For random orbit points P_1 = b a P_3 (i.e. points of the orbit with psi_b(Z(P_1)) psi_a(Z(P_2)) != 0) the lemma claims |p_a-q_b| >= c_2/2,
where c_2 is the constant of (1.3): |P_2-q_b| >= c_2 for all these points.  Printed: the minima of |P_2-q_b| and of |p_a-q_b|, and the
extreme values of the quotient |P_2-q_b|^2/|p_a-q_b|^2 (the factor that (3.1) replaces by 1+O(tau))."""
import importlib.util
sp = importlib.util.spec_from_file_location("t3", "t3_words.py"); t3 = importlib.util.module_from_spec(sp); sp.loader.exec_module(t3)
mpm = t3.mpm
for tau in (0.1, 0.06, 0.03, 0.01, 0.001, 0.0001):
    S = t3.Letters(tau); m1 = m2 = 9e9; lo, hi = 9e9, 0.0; n = 0; z = 0
    for _ in range(400):
        P = t3.mact(t3.random_g(tau*tau*1e-3), t3.MO)
        for i, ps in S.psi_all(complex(P[0])).items():
            if ps == 0: continue
            Q = t3.mact(t3.minv(S.mv[i]), P); q = S.mpq[i][1]
            for j, ps2 in S.psi_all(complex(Q[0])).items():
                if ps2 == 0: continue
                a = float(mpm.sqrt(abs(Q[0]-q)**2+Q[1]**2)); b = float(abs(S.mpq[j][0]-q)); n += 1
                m1 = min(m1, a); m2 = min(m2, b); r = (a/b)**2 if b > 0 else float('inf'); z += (b == 0); lo = min(lo, r); hi = max(hi, r)
    print(f"tau={tau:g}: letters {S.n}, pairs {n}; min |P_2-q_b| = {m1:.4f}; min |p_a-q_b| = {m2:.4f} (pairs with p_a=q_b: {z}); |P_2-q_b|^2/|p_a-q_b|^2 in [{lo:.4f},{hi:.4f}]", flush=True)
