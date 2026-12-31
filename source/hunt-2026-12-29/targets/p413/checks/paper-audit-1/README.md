# Programs of the first audit of the paper (`AUDIT-PAPER-1.md`)

Python 3 with NumPy, SciPy and mpmath; no arguments are needed. The programs test single steps of the paper, or they compute eigenfunctions on finite boxes. The computations are in floating point arithmetic. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it does | In the report |
|---|---|---|---|
| `check_lemmas.py` | `check_lemmas.txt` | random tests of Lemmas 1.1, 1.2, 1.3, 1.9, 2.3 and of formula (4.2) with the contour of the proof; the inverse in Lemma 4.1 when both particles are resonant, compared with the bound of derivation B | Sections 4 and 7 |
| `check_resultants.py` | `check_resultants.txt` | (3.2), (3.4), the limit ε → 0 of the normalized resultants, their size for boxes of 21 to 161 sites, and the gap near an exact reflection symmetry | Sections 4 and 7 |
| `check_nonflat.py` (uses `check_resultants.py`) | `check_nonflat.txt` | search for flat resonances with unfavourable data (Proposition 3.6) | Section 7 |
| `box2d.py` | `box2d.txt` | eigenfunctions of the two-particle operator on a box of 49 × 49 sites, v = cos 2πx | Section 7 |
| `box2d_final.py` (uses `box2d.py`) | `box2d_final.txt` | the same for φ = 0.25, for crossing phases, and for a case in which (0.2) holds only with a very small constant | Section 7 |
| `look2d.py` | not kept | prints where the most extended eigenfunctions of one box are large | Section 7 |

The programs which have an output here were run again on 31 December 2026, before the publication (NumPy 2.6.0, SciPy 1.18.1, mpmath 1.3.0). `check_lemmas.txt`, `check_resultants.txt` and `check_nonflat.txt` came out the same. In `box2d.txt` and `box2d_final.txt` two things depend on rounding errors and came out differently: the column `min rate`; and, for φ = 0 and for the exact crossing phases, also the numbers of states, the widths and the values of 1/IPR. In these boxes some eigenvalues are multiple or almost multiple, so the computed eigenvectors are one of many possible bases of their eigenspaces. All other numbers were the same.
