# Programs of the first audit of the paper

They belong to the report `AUDIT-PAPER-1.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 31 December 2026. This list is by the editor.
Python 3.12 with numpy, scipy, sympy, mpmath, numba and python-flint. The files `.txt` are the outputs. All of this is numerical evidence or a check of identities; no verdict of the report rests on it.

| Program | What it tests | Place in the report |
|---|---|---|
| `sym5.py` | the identities of Section 5 of the paper, exact | 7 |
| `evolve.py`, `evolve2.py` | R(C) by the author's own time evolution, for the coins of the table, for Eriksson's two coins and for C_\* | 7 |
| `finite_table.py` | the numbers of the table in the introduction as eigenvalues of R_N, cut to four digits | R1, 7 |
| `density_check.py` | the densities (5.24), (5.25) for C_\* against the time evolution | 7 |
| `final510.py` | the last step of Proposition 5.10 in ball arithmetic | 4(f), 7 |
| `cert_rerun.txt` | output of `code/cert_cstar.py`, run again by the auditor | 4(f) |
| `logcheck.py` | Proposition 4.2, Step 1: the coefficient of the logarithm at the critical orbits of a random coin | 6(B), 7 |
| `six.py` | Section 6(A) of the report: all solutions of the system for the critical orbits | 6(A), 7 |
| `notconn.py` | F9: two coins of the good set with 4 and with 6 critical orbits, exact | F9 |
| `flood.py` | flood fill in the set of the parameters (r,delta); arguments: number of grid points for r and for delta. Output for `40 40` | 4(d), 7 |
| `follow2.py` | the paths of the proof of Proposition 5.9 with 60 digits; arguments: number of start points, seed, kind of the start points (`uniform`, `edge`, `level`, `case4ii`, `tplus`). Outputs `follow2_<kind>_<seed>.txt` | 7 |
| `follow.py`, `diag.py` | an earlier version of `follow2.py` in double precision, and the search for the reason of the sign changes that it reports (lines with PROBLEM): they are rounding errors | 7 |
| `levels_test.py`, `levels_test_mp.py`, `levels_test3.py` | Lemma 5.6(a): where two levels coincide; the second program with 60 digits | 4(d), 7 |
| `cont_test.py`, `cont_test2.py` | Theorem 3 at special coins | 7 |
| `breakit.py` | attempts to find a component on which R always has a repeated eigenvalue | 7 |

`levels_core.py` and `levels_mp.py` are modules.
