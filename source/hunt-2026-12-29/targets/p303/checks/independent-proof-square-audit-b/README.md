# Programs of auditor B

They belong to the report `AUDIT-INDEPENDENT-PROOF-SQUARE-B.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 December 2026. This list is by the editor.
Python 3.12 with numpy, sympy, mpmath and python-flint. `walkM.c` computes M(s;C) from its definition. It needs FLINT 3 and must be compiled first: `gcc -O2 -o walkM walkM.c -lflint -lm`; copy `walkM` to the folder `coin82`, too.
The files `*.txt` are the outputs of the auditor. The programs were run again before the publication in the order given here, and the results were the same.

## Part 4

| Program | What it tests | Section of the report | Time |
|---|---|---|---|
| `check41.py` | (4.1), (4.2), (4.3), (2.3) and the statements (i), (ii) of 4.1 for random data | 3 (a) | 1 s |
| `check_lemma41.py` | Lemma 4.1: (2.4) against a third derivative, the signs, the action of the symmetries | 3 (b) | 4 s |
| `check_lemma42.py` | Lemma 4.2: search over the whole torus for all critical points with the energy of x_1, 12 random coins of each class | 3 (c) | 14 min |
| `check_lemma42_sym.py` | Lemma 4.2: the symmetries permute the components of each class transitively | 3 (c) | 2 s |

## Part 5, coin I (`foldcoin.py`)

| Program | What it tests | Section of the report | Time |
|---|---|---|---|
| `localdata.py` | (module) energy and eigenvector near the fold of coin I as power series | 3 (f), 5 | 1 s |
| `test52_t0.py` | (5.2), (5.3) at t=0 against M(s;C); writes `K_fit.pkl` | 3 (f) | 6 s |
| `test52_theta.py` | (5.2), (5.3) for t different from 0; needs `K_fit.pkl` | 3 (f) | 6 s |
| `test53.py` | (5.3) against direct integration; the three relations between the functions φ_{ml} in Section 4 (a) | 3 (f), 4 (a) | 35 s |
| `wronsk.py` | the identity of Section 4 (b), and c_11=0 | 4 (b) | 5 s |
| `b3.py` | B_2 and B_3 of coin I from (5.7), (5.8); needs `K_fit.pkl`, writes `B3_text.pkl` | 3 (g), (h) | 22 s |
| `b3_extra.py` | terms that do not change B_3; rank of B_3 | 3 (g), F6 | 40 s |
| `b3_coord.py` | B_3 does not change under other normal form coordinates | F4 | 2 min |
| `rank_check.py` | the eigenvalue 0 of B_3 for random data | F6 | 50 s |
| `crit_coin1.py` | all critical points of coin I | 5 | 33 s |
| `walls.py` | (module) the two critical values near the fold for t different from 0 | 5 | 1 s |
| `fit.py` | the fit of the table in Section 5 for coin I, from `results.jsonl`; needs `B3_text.pkl` | 5 | 2 s |

## Section 8.2, Proposition 5.4, uses in Part 8

| Program | What it tests | Section of the report | Time |
|---|---|---|---|
| `my82_exact.py` | the coin of 8.2, exact | 6 | 1 s |
| `my82_ball.py` | K, the data at the cusp and B_3 of 8.2 in ball arithmetic; writes `my82.pkl` | 6 | 1 s |
| `test82_K.py` | K and the data at the cusp against M(s;C); needs `my82.pkl` | 6 | 7 s |
| `test83.py` | (8.3), and the behaviour near v=-2/3 | 6, F7 | 48 s |
| `crit82.py` | all critical points of the coin of 8.2 | 7 | 13 s |
| `check85_classes.py` | the eight coins of 8.5 lie in the classes named there, exact | 8 | 1 s |
| `disc83.py` | the discriminant in 8.3, exact | F7 | 1 s |
| `check_v2.py` | the passages of 3.1, 4.2, 5.2 and 8.2 that are new in version 2; (γ) in 8.2 is exact | Addendum | 4 s |
| `check_v2_coeff.py` | step (β) of 8.2: the coefficients of the quadratic polynomial and its discriminant, exact | Addendum | 2 s |

## Folder `coin82` (coin II of Section 5, the coin of 8.2; start the programs in this folder)

| Program | What it tests | Section of the report | Time |
|---|---|---|---|
| `test52_t0.py` | as above, for the coin of 8.2; writes `coin82/K_fit.pkl` | 5 | 6 s |
| `b3.py` | as above; writes `coin82/B3_text.pkl` | 5 | 22 s |
| `fit.py` | the fit of the table in Section 5 for coin II | 5 | 2 s |
| `test_sym16.py` | B_3 for the 16 images of the coin of 8.2 | 7 | 3 min |

`recheck_fold_v2.txt` is the output of `recheck_fold.py`, a program of the author (folder `code/independent-proof-square/`), in the auditor's run.
`runall.py` with `integ.py` computed `results.jsonl` (72 integrals, about 15 minutes on 8 cores; it appends to this file). It was not run again as a whole; for both coins the integrals for the largest value of abs(t), both signs of t, were computed again with the same result. Other modules: `drv.py` (calls `walkM`), `critscan.py`, `check_lemma42.py`.
