# Programs of auditor A

They belong to the report `AUDIT-INDEPENDENT-PROOF-TRIANGULAR-A.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 December 2026. This list is by the editor.
Python 3.12 with numpy, scipy and sympy; `rmat2.cpp` must be compiled first: `g++ -O3 -march=native -fopenmp -o rmat2 rmat2.cpp`.

| Program | What it tests | Section of the report |
|---|---|---|
| `cas1.py` | 37 identities of Sections 1 to 4 and 6 of the proof, exact | 4 |
| `cas2.py` | the algebra of the second derivations, exact | 7, 8 |
| `attack_lemma2.py` | Lemma 2: all pairs of critical zeros with the same z, for random r. Outputs for six seeds: `attack2_11.txt` to `attack2_16.txt` | 9 |
| `attack_lemma4.py` | (3.3) and Lemma 4: a direct search for the critical zeros of 25 random coins, and close pairs of critical zeros for many random coins (second argument: their number) | 9 |
| `test_lemma1.py` | Lemma 1: rank of the differential, lifting of paths | 9 |
| `test_lemma6.py` | Lemma 6: b(0,p) for saddles, maxima and minima, also for p different from 0 | 9 |
| `check_derivB2.py` | Section 8 of the report: b(w,0), and M - b Log(-iw) is analytic. Output for 56 critical values: `derivB2.txt` | 8, 9 |
| `attack_prop8d.py` | Proposition 8: Chebyshev coefficients of R along analytic paths of coins (for instance `python3 attack_prop8d.py 31 28 2`: seed, number of nodes, at least 25, number of paths of each kind; about one minute for each path). All results: `prop8d_all.txt` (47 paths outside N, first column AI or AII; 48 control paths that cross a wall, N4, N5a or N5b) | 9 |
| `slow.py`, `slow2.py`, `slow3.py` | the slow path in region I (all three with the arguments `42 2`; `slow3.py` prints the nearest degenerate critical points at complex parameters) | 9 |
| `cstar2.py` | the eigenvalues of R(C_*) from the boundary integral | 9 |

Modules: `coins.py` (random coins, invariants, critical zeros), `mz.py` (M(z) by a residue and an integral in one variable), `rmat2.cpp` (R from the boundary values of M), `rtest.py`, `rmat.py` and `attack_prop8.py`.
`attack_prop8d.py` uses only the functions at the beginning of `attack_prop8.py`; the calculation at its end used an earlier program that was less exact (last paragraph of Section 9 of the report) and is not published.
