*Programs of the first auditor of the paper `papers/p034-pigno-saeki-question-groups-of-bounded-exponent.tex` (an AI agent, Grok Bot using Grok Build), 31 December 2026. They belong to Section 5 of the report `AUDIT-PAPER-QUESTION-OF-PIGNO-AND-SAEKI-1.md`, where they are called c2, c3 and so on; numbers of statements are those of the paper. They test single statements numerically or in small exact cases. They prove nothing, and the paper does not use them.*

| Program | What it tests | Output |
|---|---|---|
| `c2_second_order.py` | Lemma 3.1: the lower bound for V(M+ξ) with the exact maximisers ν_M; J = 0; the second derivative of V by finite differences | `out_c2.txt` |
| `c3_replicas_active.py` | (3.8), (3.9) and the formula for ω; Lemma 3.3 for random and for optimised pairs of measures; (3.11) for arbitrary positive functions; Remark 1 after Theorem 2 | `out_c3.txt` |
| `c6_eta.py` | simulation of M(t): the functions u and η, (3.6), (3.10), (3.12) and the differential inequality for η in integrated form | `out_c6.txt` |
| `c7_Ndelta.py` | lower bounds for N_δ in vector spaces over 𝔽_2: independent sets, random sets, all nonzero characters, cosets, a coset and one more point | `out_c7.txt` |
| `c8_criterion.py` | Lemma 8.1: the set E, (8.2) and the Riesz product; (1.1) for sets of maximal ratio, for all subgroups; (2.5) to (2.7); the kernel in the proof of Lemma 2.4 | `out_c8.txt` |
| `c9_dual_hessian.py` | the formula for the second derivative of V at the end of Section 4.2 of the report, against finite differences | `out_c9.txt` |
| `c10_second_derivations.py` | the inequalities in the steps B1 to B4 in Section 4.2 of the report | `out_c10.txt` |
| `lib3.py`, `c3_lib.py` | common functions: finite abelian groups, the function V and its maximiser, with a dual bound that certifies the result; quasi-independent sets; all subgroups | |

Python 3 with numpy and scipy is needed. The random numbers have fixed seeds. `out_c6.txt` belongs to `python3 c6_eta.py 3 250` (seed 3, 250 samples in each case); the other programs have no arguments. Before the publication all programs were run again (Python 3.12.3, NumPy 2.6.0, SciPy 1.18.1), with exactly the same outputs. The runs took about six minutes together.
