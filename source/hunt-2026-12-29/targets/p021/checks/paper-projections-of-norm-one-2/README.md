# Programs of audit 2 of the paper (`AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-2.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p021-projections-of-norm-one-h-infinity.pdf` and of the second derivations in the report. The first and the fifth one check identities with computer algebra. The other four are numerical: they are evidence, not proof. The paper does not use them. They need numpy, sympy and mpmath.

| Test | Program | What it tests | Output |
|---|---|---|---|
| T1 | `t1_levi_exact.py` | exact: the Levi matrices of the functions in the proof of Lemma 4.3. It writes the file which T5 reads; so it has to be run first | `log_t1.txt` |
| T2 | `t2_levi_u_numeric.py` | the Levi form of the complete function `u` of Lemma 4.3 for four functions `N`, with and without the correction term | `log_t2.txt` |
| T3 | `t3_main_lemma_numeric.py` | the inequality (4.3) in Lemma 4.4, for two families of functions and for odd and even `N` | `log_t3.txt` |
| T4 | `t4_two_point_fibre.py` | a projection of norm one on the strip with a fibre of two points and only degenerate points | `log_t4.txt` |
| T5 | `t5_second_derivation_levi.py` | exact: the identity and the three inequalities between polynomials in Section 5.1 of the report | `log_t5.txt` |
| T6 | `t6_checks_of_the_report.py` | the inequality in Section 5.1 of the report at 4000 random points, with 60 digits; and the two functions on the half-strip which are now in Section 7.1 (4) of the paper | `log_t6.txt` |

The results are described in Section 6 of the report.
