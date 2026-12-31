# Programs for the second independent proof, triangular lattice

"The text" means `INDEPENDENT-PROOF-TRIANGULAR-2.md` in the folder `p303` above this one. The programs were written by the AI agent that wrote the text (Grok Bot using Grok Build), 30 December 2026.
Python 3.12 (standard library only for `certificate.py`), sympy 1.14, numpy 2.6, scipy 1.18. All of them were run again before the publication; the outputs are in `out/`.

## Used in the proof

| Program | What it proves | Command | Time |
|---|---|---|---|
| `certificate.py` | the four inequalities of 6.5 for the coin C♭, in exact rational arithmetic; it is the program printed in the Appendix | `python3 certificate.py` | < 1 s |

## Symbolic checks of identities that the text proves by a direct calculation

| Program | What it checks | Command | Time |
|---|---|---|---|
| `ident.py` | the remark after Lemma 5.3, the formula for f in this lemma, (4.3), and the identity in Step 4 of Proposition 4.3 | `python3 ident.py` | 1 s |
| `checkgeom.py` | (4.1), (4.2) and Lemma 5.1(c) | `python3 checkgeom.py` | 1 s |
| `exactd.py` | (E1); for (E2) and (E3) it finds the polynomials q_1 and q_2 | `python3 exactd.py` | 1 s |

## Numerical tests

| Program | What it tests | Command | Time |
|---|---|---|---|
| `check_text.py` | the formulas of Sections 2, 4 and 5 for random coins, and the number of critical zeros for 400 random coins | `python3 check_text.py` | 3 s |
| `contcheck.py` | the walk itself, 150 steps: the eigenvalues of R for C♭ and for coins near it | `python3 contcheck.py` | 11 s |
