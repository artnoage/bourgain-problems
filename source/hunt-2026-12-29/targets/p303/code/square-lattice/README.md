# Programs for the square lattice

"The note" means "Site return operator on the square lattice: four different eigenvalues for almost every coin in U(4)" in the folder `p303` above this one.
Python 3 with numpy 2.6 and scipy 1.18; `foldball.py` needs python-flint 0.9. Each `.out` file is the output of the command in the table. Written by an AI agent (Grok Bot using Grok Build), 30 December 2026.

## Used in the proof (two programs)

| Program | What it proves | Command | Time |
|---|---|---|---|
| `foldball.py` | Section 4.5: the constants p and c are not zero (ball arithmetic, 256 bits). It also prints the other constants S_ij. | `python3 foldball.py` | < 1 s |
| `type4.py` | Section 10.5, Lemma 10.3(b): the polynomial D_pi of one explicit coin has degree 12 and no multiple zero, so d(pi) is not zero (exact arithmetic modulo a prime; no package needed). An argument chooses another prime. | `python3 type4.py` | < 1 s |

## Only tests (no proof uses them)

| Program | What it tests | Command | Time |
|---|---|---|---|
| `normalform.py` | 3.1: formulas (3.1) and (3.2) for 200 random matrices T | `python3 normalform.py` | < 1 s |
| `a2ode.py` | 4.5: the constants S_ij by integration of a differential equation | `python3 a2ode.py 0.02 0.3` | 1 s |
| `latt.py`, `latcheck.py` | 5.2, 8.1, 10.2: numbers of the lattice, exact | `python3 latcheck.py` (runs `latt.py`, too) | < 1 s |
| `wordcheck.py` | 6.4 and 9.2: state diagram, N and the steps of kappa for all words; Lemma 8.2 for all patterns with entries at most 3 | `python3 wordcheck.py` | 8 s |
| `loopsign.py` | 9.2, Step 4: relative sign of the two transports | `python3 loopsign.py` | < 1 s |
| `signcheck.py` | Lemma 7.1 for 4 random coins | `python3 signcheck.py 4` | 1 min |
| `gramcheck.py` | Lemma 7.2 for 60 random coins with r = 16: numerical periods against the Gram matrix | `python3 gramcheck.py 2 60` | 4 min |
| `type4_num.py` | 10.5: the example of `type4.py` in floating point | `python3 type4_num.py` | 20 s |
| `foldsearch.py` | Theorem D: random walk inside the component until a fold is reached | `python3 foldsearch.py 1 8 200 120` and `python3 foldsearch.py 2 14 100 120` (both outputs in `foldsearch.out`) | 2 min |
| `fold_face.py` | Theorem D: first walls on straight paths in random directions, 160 random coins | `python3 fold_face.py 160 400` | 1 min |
| `critlib.py`, `periods.py` | modules: critical points of a coin; periods of its K3 surface | | |

## For Section 14 of the paper (added on 31 December 2026)

"The paper" means `papers/p303-simple-site-return-spectrum-almost-every-coin.pdf`. No theorem depends on this program.

| Program | What it shows | Command | Time |
|---|---|---|---|
| `double_family.py` | the calculation (14.2), exact in Q(i): the coin (14.1), for which every eigenvalue of R has even multiplicity, belongs to the good set G. Needs sympy and mpmath, too; the output is in `double_family.txt`. | `python3 double_family.py` | 10 s |
