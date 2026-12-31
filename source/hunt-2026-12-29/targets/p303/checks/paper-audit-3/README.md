# Programs of the third audit of the paper

They belong to the report `AUDIT-PAPER-3.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 and 31 December 2026. This list is by the editor.
Python 3.12 with numpy, scipy, sympy, mpmath and python-flint; `forced_small.gp` is for PARI/GP. The files `.txt` are the outputs. No verdict of the report on a theorem or lemma rests on these programs. One group is more than a test: `forced_exact.py`, `forced_small_check.py` and `forced_small.gp` contain the exact calculation (14.2) for the coin (14.1) in Section 14 of the paper; `code/square-lattice/double_family.py` is a second program for it.
In five files a reference or a file name in the text was adapted for publication (`forced.py`, `forced_exact.py`, `gram_test.py`, `nested_check.py`, `tally.py`); the calculations are unchanged.

| Program | What it does | Outputs | Place in the report |
|---|---|---|---|
| `forced_exact.py` | exact in Q(i): two coins with V conj(C) V^{-1} = C that belong to the good set G; also a module | - | 3(h) no. 2; 6 no. 11 |
| `forced_small.py` | the search for such a coin with small entries | - | 6 no. 11 |
| `forced_small_check.py` | the coin (14.1) of the paper, exact; eigenvalues in floating point | `forced_small_check.txt` | 3(h) no. 2; 6 no. 11 |
| `forced_small.gp` | the same exact calculation with PARI/GP | `forced_small_gp.txt` | 3(h) no. 2; 6 no. 11 |
| `forced.py`, `forced2.py` | four random coins of this family and coins with the symmetry of the square, floating point | `forced.txt`, `forced2.txt` | 3(h); 6 no. 10 |
| `thimble_all.py` with `thimble.py`, `thimble2.py` | Lemma 9.6: the Gram matrix by thimbles for all 70 words and both signs, exact; 3 minutes | - | 3(a); 6 no. 1 |
| `enum_e.py` | Lemma 10.6: the vector e for all integer data in a box, exact; the two arguments are the bounds for m and for mu | `enum_e.txt` (bounds 2, 3), `enum_e_3_5.txt`, `enum_e_4_6.txt`, `enum_e_5_8.txt`, `enum_e_6_10.txt` | 6 no. 2 |
| `enum_e2.py` | Lemma 10.6, the exceptional case in case 3, exact | `enum_e2.txt` | 6 no. 2 |
| `lattice_check.py` | the lattice numbers of Sections 8, 9.7 and 12.3 from the 14 vertices of the polytope, exact | `lattice_check.txt` | 6 no. 3 |
| `type4_exact.py` | Section 13.3 over Q(i), exact; also a module | - | 3(g); 6 no. 4 |
| `nested_check.py` | the half circles in Section 4.2 of the report, exact | `nested_check.txt` | 4.2; 6 no. 15 |
| `walk.py` | words and critical points of random coins; also the module for the programs below | - | 6 no. 5 |
| `gram_test.py`, `integers_test.py` | Lemma 9.6 by numerical periods for coins with r = 16; arguments: seed, number of coins | - | 6 no. 6 |
| `flow2.py gram` | Lemma 9.6 and the volume by numerical periods, r = 8 to 16; further arguments: seed, number of coins (output: seed 2, 60 coins) | `gram_all_r.txt` | 6 no. 6 |
| `flow.py` | the flow of Section 10.4 for coins with r = 16; arguments: seed, number of coins (outputs: seeds 101 to 107) | `flow_101.txt` to `flow_107.txt` | 6 no. 7 |
| `flow2.py flow` | the flow for r < 16, first stage; further arguments: seed, number of coins. The seeds of the seven outputs are not recorded, so they could not be reproduced | `flow2_1.txt` to `flow2_7.txt` | 6 no. 7 |
| `flow3.py` | the flow on the strata of Section 10, r at most 14; arguments: seed, number of coins; about 10 minutes for one coin | `flow3_1.txt` to `flow3_8.txt` (seeds 301 to 308) | 6 no. 7 |
| `tally.py` | the table in 6 no. 7 from the outputs of `flow3.py` | - | 6 no. 7 |
| `detail.py` | one trajectory of `flow3.py` in detail; arguments: seed, number of the coin; about 10 minutes | `detail_301_0.txt`, `detail_301_2.txt` | 4.3 |
| `bounded_test.py`, `bounded_test2.py`, `bounded_test3.py` | Lemma 11.1 and Proposition 11.2 for sequences of coins; the first one has the seed as argument | `bounded_1.txt`, `bounded_2.txt`; `bounded2.txt`; `bounded3.txt` | 3(f); 6 no. 8 |
| `cross.py` | how a class b_j changes when a pair of non-real critical points crosses an N-phase; arguments: seed, number of cases (outputs: seeds 1 and 2, 6 cases each) | `cross_1.txt`, `cross_2.txt` | 3(b); 6 no. 9 |
| `constants7.py` | the constants of Lemmas 7.8 to 7.10 | `constants7.txt` | 6 no. 13 |
| `sec5_check.py`, `sec5_count.py`, `cstar7.py` | identities of Section 5, exact; number of critical orbits for random points; the numbers of Lemma 5.11 in floating point | `sec5_check.txt`, `sec5_count.txt`, `cstar7.txt` | 6 no. 14 |

`periods.py` is a module (periods of the surface).
