# Programs of audit 3 of the paper (`AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-3.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p021-projections-of-norm-one-h-infinity.pdf`. They are evidence, not proof, and the paper does not use them. They need numpy, the first one also sympy.

| Program | What it tests | Output |
|---|---|---|
| `thmD_test.py` | the first part of Theorem D for finite Blaschke products of degree 2 and 3 and several functions `g`, some of them with zeros in the disc or on the circle. In the last two tests `g` is not orthogonal to the range of the multiplication by the Blaschke product, and there the statement must fail | `thmD_test.txt` |
| `prop62_test.py` | Proposition 6.2 for three operators and `k = 2`: the difference between the product of the three operators and a multiple of the inclusion, and the integrals which have to be small | `prop62_test.txt` |
| `lemma43_test.py` | Lemma 4.3 for one function `N` in dimension 2: the smallest eigenvalue of the Levi form at 400000 points, for several values of the two constants | `lemma43_test.txt` |

The results are described in Section 7 of the report.
