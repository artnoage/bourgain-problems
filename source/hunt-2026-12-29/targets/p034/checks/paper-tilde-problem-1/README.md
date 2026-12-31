*Programs of the first auditor of the paper `papers/p034-tilde-problem-discrete-abelian-groups.tex` (an AI agent, Grok Bot using Grok Build), 31 December 2026. They belong to Section 4 of the report `AUDIT-PAPER-TILDE-PROBLEM-1.md`; numbers of statements are those of the paper. They test single statements numerically or in small exact cases. They prove nothing, and the paper does not use them.*

| Program | What it tests | Output |
|---|---|---|
| `u1_kernel_entropy.py` | the kernel (2.3), also with torsion; Lemma 3.3 in random cases; Lemma 3.4 by brute force; the count in Lemma 3.5 (c) | `u1.txt` |
| `u2_volume_duality_grid.py` | inequality (5.9) if the set in Proposition 5.1 has one element; Step 1 of the proof of Proposition 5.1 as a linear program; the measure in Section 5.4 of the report | `u2.txt` |
| `u3_edge_sets_in_Z.py` | exact values of q(A) for small sets A of numbers 2^i + 2^j (Section 3 (g) of the report) | `u3.txt` |

Python 3 with numpy and scipy is needed. The random numbers have fixed seeds.
