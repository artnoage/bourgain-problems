# Programs of auditor E

They belong to the report `AUDIT-INDEPENDENT-PROOF-SQUARE-E.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, on 30 and 31 December 2026. This list is by the editor.
Python 3.12 with numpy, scipy, sympy and python-flint.

| Command | What it tests | Section of the report | Time |
|---|---|---|---|
| `python3 step1.py` | exact: the data of the eight coins in 8.1 and 8.5, critical points, poles, residues | 3 (a) | 2 s |
| `python3 m0.py` | M_0 by (8.4), balls | 3 (b), 4.1 | 6 s |
| `python3 num_M.py` | M(iσ;C) by direct integration against (8.4). Outputs: `num_M_*.txt`, one for each coin (`Bg` is [B>], `Bl` is [B<]) | 3 (b) | 4 min |
| `python3 table.py` | exact: the table for Φ_3, Φ_4, Φ_5 in 8.4 | 3 (c) | 4 s |
| `python3 looptest.py` | the same table from the difference equation of P_1, 50 digits | 3 (c) | 4 min |
| `python3 per_test.py` | a_j(s,t) as integrals over the vanishing cycle; (6.3) | 3 (d) | 34 s |
| `python3 case2_a.py` | exact: the curve C(t) of 8.4; motion of u_2(t) | 2 (Finding 1), 3 (d) | 1 s |
| `python3 case2_b.py` | β_1, β_2, 𝔅 with F(t), with F(0) and from the formulas of 8.4 | 2 (Finding 1), 3 (d) | 16 s |
| `python3 own_F.py` | F_1 to F_6 for the eight coins, balls with 300 bits | 3 (e) | 12 s |
| `python3 repro.py` | all printed digits of the table in 8.5 | 2 (Findings 2, 3) | 19 s |
| `python3 direct_C.py` | (C2), (C4), (C5), (C6) by direct minimisation, without the F_i | 3 (e) | 22 s |
| `python3 testB.py` | three more coins of the class (B) | 3 (e) | 3 s |
| `python3 loop_const.py` | the constants of (6.15) to (6.19) from the loop formula (6.5) | 4.4 | 62 s |
| `python3 e2e.py SS+ 1e-5,1e-7,1e-9` | R(C(t)) near the coin [SS+] against P_1, 8 processes. Output: `e2e_SSp.txt` | 4.3 | 16 min |
| `python3 e2e.py 'EE+,C+,B>,SS-,EE-,B<,C-' 1e-8` | the same for the other seven coins. Output: `e2e_rest.txt` | 4.3 | - |
| `python3 e2e_conv.py SS+` | accuracy of the quadrature for R(C(t)) | 4.3 | 2 min |
| `python3 e2e_full.py 'SS+,EE+,C+' 1e-5` | R(C(t)) in the blocks xx, xf, ff against model integrals that contain only the data of the wall. `e2e_full.txt` has the coins of this and of the next line | 4.3 | - |
| `python3 e2e_full.py 'B<,EE-' 1e-5` | the same, two more coins | 4.3 | - |
| `python3 e2e_full_small.py SS+ 1e-6 24` | the same at a ten times smaller t, side t>0. Output: `e2e_small_SSp.txt`, and in the same way for the other coins except [C-] (`p` is +, `m` is -, `gt` is >, `lt` is <) | 4.3 | 4 min |
| `python3 crit_all.py 'C-,C+,SS+,SS-,EE+,EE-,B>,B<' 1e-6 120,240` | complete lists of the critical points near the eight coins, with the count of extrema and saddles | 4.3 | 6 min |
| `python3 e2e_full_all.py C- 1,-1 1e-6 24` | all blocks for [C-], both sides, with the complete list of critical points. Output: `e2e_all_Cm.txt` | 4.3 | 12 min |
| `python3 e2e_full_all.py SS+ -1 1e-6 24` | the same for [SS+], side t<0. Output: `e2e_neg_SSp.txt`, and in the same way for the other coins | 4.3 | 2 min |
| `python3 e2e_full_all.py EE+ 1,-1 1e-5 128` | [EE+] at t=1e-5 with a finer quadrature. Output: `e2e_EEp_1e-5_ns128.txt` | 4.3 | - |
| `python3 e2e_xx_all.py C- 1e-8` | the xx-block for [C-] with the complete list. Output: `e2e_xx_Cm.txt` | 4.3 | 19 min |
| `python3 fullblock_table.py` | the table "All blocks" from the outputs `e2e_full.txt`, `e2e_small_*.txt`, `e2e_all_*.txt`, `e2e_neg_*.txt` | 4.3 | 1 s |
| `python3 model_loop.py 'SS+,SS-,EE+,EE-'` | the same model integrals against the loop formula (6.5), both sides. `model_loop.txt` has the coins of this and of the next line | 4.3 | 11 min |
| `python3 model_loop.py 'B>,B<,C+,C-'` | the same, the other four coins | 4.3 | 11 min |
| `python3 random_coins.py 30` | the eigenvalues of R for 30 random coins | 5 | 8 min |
| `python3 fourier_check.py` | (0.1) for the Fourier coin and the Grover coin against the published eigenvalues | 5 | 54 s |
| `python3 basis_check.py` | F_3 to F_6 under a change of the basis F of U^⊥ | 2 (Finding 5) | 1 s |
| `python3 v2_table.py` | version 2: all 66 numbers in the table of 8.5, read from the text, against balls | addendum | 8 s |
| `python3 v2_fold_tau.py` | version 2, exact: 8.2 (β) and (γ) | addendum | 1 s |

The programs were run again before the publication; the results were the same. "-" in the column of the times means that the program was not run again.

The file `v2_table.txt` is the output for version 2, where one number in the table (F_2 for [B<], order (12)) was not correctly rounded. This number is corrected in the published text; the program, which now reads the published text, finds all 66 numbers correctly rounded.
For [C-] a first run of `e2e_full_small.py` failed, because the search for critical points in `endtoend.py` had missed 2 of the 16 points. The auditor then wrote `crit_all.py`, which finds complete lists; for the other seven coins the first lists were complete. `e2e_all_Cm.txt` replaces the failed run.
For [EE+] at t=1e-5 the relative difference 2e-2 in the ff-block of `e2e_full.txt` is partly an error of the quadrature. With the finer quadrature in `e2e_EEp_1e-5_ns128.txt` it is 5.5e-3 and 4.3e-3; the report uses these numbers.
Some outputs end with the running time.

Modules: `gq.py` (arithmetic in Q(i)), `coins.py` (the eight coins), `periods.py` (period integrals), `endtoend.py` (R from its definition, about 20 digits).
