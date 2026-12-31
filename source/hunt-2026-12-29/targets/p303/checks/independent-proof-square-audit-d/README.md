# Programs of auditor D

They belong to the report `AUDIT-INDEPENDENT-PROOF-SQUARE-D.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 December 2026. This list is by the editor.
Python 3.12 with numpy, scipy, sympy, mpmath and python-flint.

| Command | What it tests | Section of the report | Time |
|---|---|---|---|
| `python3 sym_checks.py` | exact: the algebra of 7.9(b), 7.10, (7.1) to first order, the identity for F_6 in 8.5 | 5 | 3 s |
| `python3 phi_table.py` | exact: the table for Φ_3, Φ_4, Φ_5 in 8.4 from (6.4), (6.5), (6.14) | 6 | 2 min |
| `python3 test_lemma71.py` | Lemma 7.1: search for counterexamples, with and without (C6) | 5 | 4 min |
| `python3 test_trunc.py` | data in the form of Proposition 6.3 that violate one of the conditions (C4), (C5) | 5 | 2 s |
| `python3 test_regimes.py` | Lemma 7.2, and all cases of 7.5 to 7.10 for random data (an argument changes the seed) | 5 | 3 min |
| `python3 test_lemma72.py` | Lemma 7.2 block by block; 7.7 and 7.9 for g=3 in Case II (an argument changes the seed) | 5 | 54 s |
| `python3 test_frame.py 2 2` | finding m5: moving and constant frames in (6.18) give the same Γ, 𝓚, 𝔅 | 2 | 1 s |
| `python3 test_k4.py 3` | 7.9(b) with c'=c''=0: the distance to the derogatory set (the argument is the seed). Lines 1 to 4 of `test_k4.txt` | 5 | 3 min |
| `python3 test_k4.py 8` | the same, lines 5 to 8 of `test_k4.txt` | 5 | 2 min |
| `python3 synth.py 1 1` | (6.14) to (6.16), Case I, saddles: direct integration for a synthetic M. Output: `int_1_1.txt` | 5 | 5 min |
| `python3 synth.py 1 1 ff` | the same, ff-block. Output: `int_1_1_ff.txt` | 5 | 7 min |
| `python3 synth.py 2 2` | (6.14) to (6.17), Case II: direct integration for a synthetic M. Output: `int_2_2.txt` | 5 | 4 min |
| `python3 synth.py 2 2 ff` | the same, ff-block. Output: `int_2_2_ff.txt` | 5 | 5 min |
| `python3 synth.py 1 3 ext` | Case I, extrema. Output: `int_1_3_ext.txt` | 5 | 2 min |
| `python3 synth.py 1 3 ext ff` | the same, ff-block. Output: `int_1_3_ext_ff.txt` | 5 | 5 min |
| `python3 synth_loop.py 1 1` | (6.5) against (6.16), Case I, saddles. Output: `loop_1_1.txt` | 5 | 60 s |
| `python3 synth_loop.py 1 3 ext` | the same for extrema. Output: `loop_1_3_ext.txt` | 5 | 30 s |
| `python3 synth_loop.py 2 2` | (6.5) against (6.19), Case II. Output: `loop_2_2.txt` | 5 | 20 s |
| `python3 fcoins.py` | the table of 8.5 from the definitions, not certified, 8 processes. Output: `fcoins.txt` | 6 | 32 s |
| `python3 f1_scaling.py` | finding m6: F_1 of the table for one rule for the critical vectors; reads `fcoins.txt` | 2, 6 | 1 s |
| `python3 R_eightcoins.py 480` | R(C_0) at the eight coins of 8.5 from the renewal equation (480 steps). Output: `R_eightcoins.txt` | 6 | 3 min |
| `python3 test_gprime.py 3` | version 2: the formula for G' in Lemma 7.2, block by block (the argument is the seed). First half of `test_gprime.txt` | Addendum, E | 2 s |
| `python3 test_gprime.py 8` | the same, second half of `test_gprime.txt` | Addendum, E | 2 s |
| `python3 fcoins_v2.py` | version 2: the table of 8.5 with the vectors and the row scalings stated there, 8 processes. Output: `fcoins_v2.txt` | Addendum, E | 30 s |
| `python3 v2_checks.py` | version 2: the printed digits of 8.5, the numbers m of finding m4, sample points of the regimes of Part 7; reads `fcoins_v2.txt` | Addendum, E | 1 s |

The programs were run again before the publication; the outputs were the same, except for the running times.
