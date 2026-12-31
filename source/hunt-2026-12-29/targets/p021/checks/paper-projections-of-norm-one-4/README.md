# Programs of audit 4 of the paper (`AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-4.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p021-projections-of-norm-one-h-infinity.pdf` and of the second proof in Section 7.A of the report. The first three check identities with computer algebra. The others are numerical: they are evidence, not proof. The paper does not use them. They need numpy, sympy and mpmath; the programs of the search need cvxpy.

| Program | What it tests | Output |
|---|---|---|
| `sym_levi_v.py` | exact: the Levi matrix of the function `v` in the proof of Lemma 4.3 | `sym_levi_v.txt` |
| `sym_K.py` | exact: the identities in Section 7.A of the report | `sym_K.txt` |
| `sym_check_short.py` | exact: the same identities, computed in another way | `sym_check_short.txt` |
| `num_K_random.py` | the inequality in Section 7.A at 1200 random points, without special coordinates | `num_K_random.txt` |
| `num_psh.py` | Lemma 4.3 in double precision. The negative eigenvalues in its output are rounding errors, see the next program | `num_psh.txt` |
| `num_psh_recheck.py` | it repeats `num_psh.py` and computes all points with a negative eigenvalue again with 80 digits: no eigenvalue is negative | `num_psh_recheck.txt` |
| `num_psh_mp.py` | Lemma 4.3 with 80 digits, with and without the correction term | `num_psh_mp.txt` |
| `num_three.py` | three disjoint sets on the boundary of the strip: an attempt to break Corollary 4.2 | `num_three.txt` |
| `num_three_search.py`, `num_three_search2.py` | a search for partitions for which the number in `num_three.py` is small | `num_three_search.txt`, `num_three_search2.txt` |
| `num_simplest_case.py` | Lemma 5.4 in the simplest case, where the product of the two operators is known in closed form | `num_simplest_case.txt` |
| `num_example_auditor2.py` | the two functions on the half-strip which are now in Section 7.1 (4) of the paper | `num_example_auditor2.txt` |

The results are described in Section 9 of the report.
