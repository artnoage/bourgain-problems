# Programs for the independent proof, triangular lattice

"The text" means `INDEPENDENT-PROOF-TRIANGULAR.md` in the folder `p303` above this one. The programs were written by the AI agent that wrote the text (Grok Bot using Grok Build), 30 December 2026.
Python 3.12 with numpy 2.6, sympy 1.14 and mpmath 1.3; gcc 13.3 for `walk.c`. All of them were run again before the publication, on a machine with 8 cores; the outputs are in `out/`.

The proof does not use a program (Section 12 of the text). `verify.py` and `coef2.py` repeat its identities and rational numbers in exact arithmetic. The other programs are numerical tests.

## Exact arithmetic

| Program | What it does | Command | Time |
|---|---|---|---|
| `verify.py` | the identities (2.2), (2.3), (3.4), (6.2), (6.3) and those of Sections 7 and 8; the series (8.10) to (8.12) up to n = 60; the numbers t_n, s_n, the constants for n >= 9 and the final comparison in 8.7 | `python3 verify.py` | 2 s |
| `coef2.py` | (8.3) with (8.14) against a direct enumeration of the paths, n <= 14 | `python3 coef2.py` | < 1 s |

## Numerical tests

| Program | What it tests | Command | Time |
|---|---|---|---|
| `walk.c`, `rwalk.py` | the walk itself, step by step, with absorption at the site 0, here up to 300 steps: the matrix R for the Grover coin, for the coin C_* of Theorem 2, for another reflection and for the Fourier coin | `gcc -O3 -fopenmp walk.c -o walk -lm`, then `python3 rwalk.py 300` | 1 s |
| `haar.py` | the smallest distance of two eigenvalues for 60 random coins, 120 and 240 steps (it needs the program `walk`) | `python3 haar.py` | 5 s |
| `logcheck.py` | Lemma 6: the coefficient of the logarithm near 12 critical values of 3 random coins | `python3 logcheck.py` | 5 min, 12 GB of memory |
| `chambers.py` | the number of saddles and of extrema for 600 random parameters, for each type of Section 6 | `python3 chambers.py 1 600` | 6 s |
| `paths_mp.py` | the paths of Section 6 for 440 random parameters of the types A to E, with 60 digits | `python3 paths_mp.py` | 12 s |

The second three-state coin in the table of the paper (Section 12 of the text) is not in `rwalk.py`. This command prints its three eigenvalues after 300 steps, 0.5464, 0.6366, 0.6366:

```
python3 -c "from rwalk import *; h=1/np.sqrt(2); print(np.round(np.linalg.eigvalsh(R_partial([[0,0,1],[h,h,0],[h,-h,0]],300)[0]),4))"
```
