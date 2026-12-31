# Programs of audit 2 of the paper

They belong to `AUDIT-PAPER-TRANSLATION-INVARIANT-SUBSPACES-2.md`, Section 5. They give numerical evidence only; no verdict depends on them. The numbers of formulas and statements are those of the paper. Python 3 with numpy and scipy. All files must be in one folder, because some programs use others.

| Program | What it tests | Output |
|---|---|---|
| `sec5_tests.py` | Lemmas 5.2, 5.3 and 5.4 and the norm 2(k+1)/(k+2) | `sec5_tests.txt` |
| `sec8_basis.py` | the construction in 8.2: blocks, supports, orthogonality, the number 122, the constant of Step 4 on grids | `sec8_basis.txt` |
| `lemma91_test.py` | the counting in the proof of Lemma 9.1, the sets in the proofs of Theorem 1.2(b) and of the converse, Lemma 8.1(a) | `lemma91_test.txt` |
| `second_derivations.py` | the second derivations in Section 4 of the report (uses `sec8_basis.py`) | `second_derivations.txt` |
| `pnorm.py` | lower and upper values for the norm of P_Λ, for one degree k and one set Λ (used by `families.py` and `transition_search.py`) | |
| `families.py` | these norms for 17 families of sets, k = 64, 128, 256 and k = 512 | `families_a.txt`, `families_b.txt` |
| `large_k.py` | the norm of the orthogonal projection onto E_Λ, k = 10² to 10⁶ (uses `sec8_basis.py`) | `large_k.txt` |
| `transition_search.py` | local search for a set Λ that is even on the left and odd on the right and has a small norm (uses `pnorm.py`) | `transition.txt` |
| `window_walk.cpp` | exact search for the core of Proposition 7.2, for windows of constant length W, all sums d: L = 1, W ≤ 27 and L = 2, W ≤ 26 | `window_walk_L1.txt`, `window_walk_L2.txt` |
| `window_walk2.cpp` | the same for L = 2 and W ≤ 64 with a faster method; the single points of d are not counted | `window_walk2_L2.txt` |
| `window_walk0.cpp` | the same for d = 0, L = 1, 2, 3 and W ≤ 64 | `window_walk0_L1.txt`, `window_walk0_L2.txt`, `window_walk0_L3.txt` |
| `window_walk_check.py` | an independent check of `window_walk.cpp` for small W, directly from the definition | `window_walk_check.txt` |

The degrees k are arguments, for example `python3 families.py 64 128 256`, `python3 large_k.py 1e2 1e3 1e4 1e5 1e6`, `python3 transition_search.py 36 64 100 144`.

The C++ programs are compiled with `g++ -O2 -std=c++17 -fopenmp`. The arguments are L and the lengths W, for example `./window_walk 2 6 8 10`; for `window_walk2.cpp` only the lengths W. The case L = 3 of `window_walk0.cpp` needs much memory for large W.

`sec5_tests.txt`, `sec8_basis.txt` and `second_derivations.txt` are the outputs of a second run, which was made for the publication. Their numbers agree with the report. In `transition.txt` the warnings of numpy are left out.
