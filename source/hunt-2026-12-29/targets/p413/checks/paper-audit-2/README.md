# Programs of the second audit of the paper (`AUDIT-PAPER-2.md`)

Python 3 with NumPy and SciPy. `exponents.py` computes with rational numbers and is exact. The other programs use floating point arithmetic; they are evidence, not proof. The paper does not use any of them.

| Program | Output | What it does | In the report |
|---|---|---|---|
| `exponents.py` | `exponents.txt` | 44 inequalities between the exponents of Sections 5 and 6 of the paper | Section 3 |
| `comparison_functions.py` | `comparison_functions.txt` | the elementary inequalities of the second derivation of Proposition 6.1 | Section 7.1 |
| `crossing_count.py` | – | the operator on a box near a crossing phase; used by the programs of the next three lines | |
| `crossing_count2.py` | `crossing_count2.txt` | number of eigenvalues near 0 as a function of the distance to the crossing phase | Section 8, item 1 |
| `inverse_stats.py` | `inverse_stats.txt`, `near_f0.txt` | norm and decay of the inverse with absorption in the layer, N = 20; `near_f0.txt`: energies near f(0) | Section 8, items 2 and 3 |
| `inverse_sparse.py` | `inverse_sparse.txt` | the same for N = 40 and 60 | Section 8, items 2 and 6 |
| `crossing_determinant.py` | `crossing_determinant.txt` | the matrices and the determinant of the proof of Proposition 6.1, N = 14 | Section 8, item 4 |
| `slopes.py` | `slopes.txt` | density of the slopes of the eigenvalue branches (Lemmas 6.2, 6.3) | Section 8, item 5 |

`run_all.sh` contains the arguments of `crossing_determinant.py` and `inverse_stats.py`. The file `near_f0.txt` was made with `inverse_stats.py 6 20 u E 40 1e-3` for the eight pairs u, E which are named in it. The other programs need no arguments.

All programs of this table were run again on 31 December 2026, before the publication (NumPy 2.6.0, SciPy 1.18.1); all outputs came out the same.
