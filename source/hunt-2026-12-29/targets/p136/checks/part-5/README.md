# Programs for Part 5 of the note

All proofs in Part 5 (`NOTE-PART-5.md`, `NOTE-PART-5-2.md`, `NOTE-PART-5-3.md`) are by hand, and all files in this folder are tests. (Only Proposition 30.4 and the last sentence of 30.8 depend on a program: they use the construction of Part 3 with its exact script `configB.py`, which is in `checks/part-3`; the facts (C1) to (C6) checked there are confirmed independently by `first-agent/check_part3_C.py`.) The formula in Proposition 26.1(i) has a proof by hand (Lemmas 31.1 and 31.2) and three independent exact confirmations from the iterated brackets, `formula8.py`, `second-agent/p5v2_grid.py` and `first-agent/check_p6_grid.py`.

The programs were written for the author's work on the text. Some of them belong to earlier versions of it; the numbers of the statements and formulas are those of the published version. The folders `first-agent` and `second-agent` contain the programs of the two AI agents who checked earlier versions of the text for the author (see the beginning of the note and 32.3). Start a program in its own folder.

## Author

* `formula8.py`: the coefficient in Proposition 26.1(i) as a rational function of G, from the iterated brackets (sympy). It uses functions of `check_order8.py`.
* `check_chains.py`: all tables and displayed sums in the proof of Lemma 31.2 (sympy).
* `check_lemma311.py`: Lemma 31.1 against the iterated brackets for 95 random octets, d = 1, 2, 3 (exact). It uses `second-agent/p5_order8.py`.
* `check_example.py`: the example with the table X, Y, Z after Lemma 27.1 (sympy).
* `check_identity.py`: Lemma 27.1 for 927 random rational configurations, d = 1 to 4, rotations and reflections, also with fixed c+k modulo 3 (exact).
* `check_E6.py`: Lemma 29.2 with arbitrary weights for all non-trivial resonant sextuples with |n_i| <= 3, d = 2, and the identity (29.3) on a finite set of modes (exact).
* `ampN.py`, `check_order8.py`: coefficients of order six and eight, by a recursion for tree diagrams and by the brackets; Proposition 26.1(ii) (exact, partly in Q(sqrt 2)).
* `check_slow6.py`: formula (30.10) for all resonant monomials of degree six with modes in {-3,...,6}, and the constants in (30.12) (exact).
* `check_actions.cpp`, `out_check_actions.txt`: the cubic system on the 15 modes of the example (26.6), with all nine inner modes and with one of them removed (floating point). Compile with `g++ -O3 -march=native -ffast-math`; arguments `0.05 0.004 30000 k`, k = 0 (all modes) or k = 1, ..., 9 (inner mode k removed).

The files `out_*.txt` are the outputs.

## First agent (folder `first-agent`)

* `check_p5_order8.py`, `check_p5_E6.py`, `check_p5_lemma293.cpp`: independent programs for Proposition 26.1, Lemma 29.2 with (29.3), and the estimate (29.5).
* `check_p5v2_cor262.py`: the coefficient of Proposition 26.1(i) for the matrix with the entries 1, sqrt 2, 3, exactly in Q(sqrt 2); a phase dependent resonant monomial of degree four on the square torus.
* `check_p5v2_d1_hierarchy.py`, `check_p5v2_d1_order8.py`: for d = 1 and F = 0 also the terms of degree eight of the normal form depend only on the actions (exact, for finite sets of modes).
* `check_p5v2_exponents.py`: the exponents in 30.4, 30.7 and 30.8.
* `check_p5v2_mass_trick.py`: replacement of P by mass times P (floating point); it belongs to the earlier proof of Proposition 30.4.
* `check_p6_Z6.py`: formula (30.10) (exact). `check_p6_slow.py`: the reduction to (30.12) (floating point).
* `check_p6_edge.py`: the estimates of the items 3 to 8 in Step 3 of 30.7 for m = 2 and toy parameters (floating point, 80 bits).
* `check_p6_octets.py`: the coefficients of the octets in Section 31 (exact). `check_p6_B4.py`: the dimension of the space of solutions of the functional equation on a finite box (exact, modulo a prime).
* `check_p6_grid.py`: the formula in Proposition 26.1(i) again by interpolation, with another grid and another program for the brackets (complete, i.e. it is also a proof).
* `check_v5_lemma31.py`: Lemma 31.1 for 220 octets in d = 1, 2, 3, also with different second moments, against the iterated brackets; all tables and sums in the proof of Lemma 31.2 with A, B, C as variables (exact, written independently).
* `check_part3_C.py`: the facts (C1) to (C6) of Part 3, 15.2 (exact, written without looking at `configB.py`).

## Second agent (folder `second-agent`)

* `p5_identities.py`, `p5_identities_core.py`, `p5_brackets.py`, `p5_order8.py`, `p5_diagonals.py`: independent programs for Lemma 27.1, the brackets (27.4), (29.2), (29.3), (30.2), Proposition 26.1, and the terms which depend only on the actions.
* `p5_lemma293.cpp`, `p5_c2a.cpp`: the estimate (29.5), and its case C2a.
* `p5v2_grid.py`: a second exact computation of the formula in Proposition 26.1(i), by interpolation (complete, i.e. it is also a proof).
* `p5v3_lemma31.py`: Lemma 31.1 for 361 octets in d = 1, 2, 3 against the iterated brackets, and all sums in the proof of Lemma 31.2 (exact, written independently).
* `p5v2_d1.py`: order six in dimension one, formula (30.10) (exact). `p5v2_d2.py`: a second obstruction at the order eight for d = 2 (exact). `p5v2_octets.py`: the coefficients of the octets for d = 2, 3, 4 (exact). `p5v2_slow.py`: the reduction to (30.12) (floating point).
* `p5v7_checks.py`: the sum (31.1) for all 204 resonant octets without common index with modes in {0,...,14} and smallest mode 0, d = 1 (all are 0), and the linear combination in the proof of additivity in Section 31 (exact).
