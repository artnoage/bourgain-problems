# Programs of the first audit of the paper (`AUDIT-PAPER-1.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `t31.py` | `t31.txt` | Lemma 3.1 by residues, and Corollary 3.2 by the real roots of polynomials (60 digits) | Section 6 |
| `t41.py` | `t41.txt` | Lemma 4.1: random products, and a search for the minimum | Section 6 |
| `tmisc.py` | `tmisc.txt` | (3.7), (3.8), (4.4), (4.5), Lemma 4.3, and the matrix of Section 5.3 of the report (40 and 400 digits) | Sections 5.3 and 6 |
| `t44.cpp` | `t44.txt` | Lemma 4.4 for K = 50, 10 and 4 | Section 6 |
| `t44b.py` | `t44b.txt` | Lemma 4.4 for K = 61958, which the proof allows, with random k and exact phases | Section 6 |
| `t42.py` | `t42.txt` | Proposition 4.2 for barriers with up to 400 places behind a random potential | Section 6 |
| `t71.py` | `t71.txt` | Lemma 7.1: the modulus and the residue class with explicit primes, and random members of the class | Section 6 |
| `tconst.py` | `tconst.txt` | the constants of the paper in the order in which they are chosen, for three examples | Section 6 |
| `tB.py` | `tB.txt` | the inequality ‖P‖ ≤ ρ_m F of Section 5.2 of the report, for random products | Section 5.2 |
| `tfrac.cpp` | `tfrac.txt` | the inequalities of Section 5.2 of the report for solutions behind a random potential | Section 5.2 |

The Python programs need no arguments. `t44.txt` and `tfrac.txt` come from these commands:

```
g++ -O2 -fopenmp -o t44 t44.cpp
./t44 50 1 0.6 2.4 1 1 1 40
./t44 50 2 0.6 2.4 1 1 1 40
./t44 50 3 0.6 2.4 1 1 1 40
./t44 50 4 0.6 2.4 1 1 1 12
./t44 50 3 0.6 2.4 0.3 0.3 1 40
./t44 50 3 0.6 2.4 5 5 1 60
./t44 10 6 0.6 2.4 1 1 2 40
./t44 4 8 0.6 2.4 1 1 3 60
g++ -O2 -fopenmp -o tfrac tfrac.cpp
./tfrac 50 2 40 1 1 40
./tfrac 12 3 60 1 1 40
./tfrac 12 3 60 2 1 40
```

The arguments of `t44` are K, m, k_1, k_2, c_0, C_0, the seed of the random signs and values, and the number of sample points for one turn of the fastest phase. The arguments of `tfrac` are K, m, the length x of the potential before the barrier, the size of the potential, its kind before the barrier (1 means random), and the number of sample points for one turn.

In the comments and outputs, "derivation A" is Section 5.3 of the report, and "derivation B" (in `tfrac.cpp`: "second derivation") is Section 5.2. In `t41.txt` the value 1000000000 means that no search for the minimum was made.

All programs were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, g++ 13.3.0). The text files are the outputs of these runs. They agree with all outputs which the auditor kept. For `tfrac.cpp` and for m = 1, 2, 3 in `t41.txt` there were none, and the arguments of `tfrac` were chosen for the new runs. Running times: `t71.py` 200 s, `t41.py` 90 s, `t31.py` 45 s, each of the others less than 20 s.
