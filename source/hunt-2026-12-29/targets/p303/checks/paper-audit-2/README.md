# Programs of the second audit of the paper

They belong to the report `AUDIT-PAPER-2.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 and 31 December 2026. This list is by the editor.
Python 3.12 with numpy, scipy, mpmath and python-flint; `type4_own.gp` is for PARI/GP. The results are in Part 6 of the report; the outputs were not kept. All of this is numerical evidence; no verdict of the report rests on it.

| Program | What it tests | Item of Part 6 |
|---|---|---|
| `sij_contour.py` | the five constants of Lemma 7.10 by numerical integration, without Gamma values | 1 |
| `printed132.py` | the program that is printed in Section 13.2 of the paper | 1 |
| `logtest.py` | Proposition 7.5 on a model with 2x2 matrices, 120 digits | 2 |
| `t10.py` | the formulas for J_0 and J_1 in `logtest.py` against a direct integration | 2 |
| `t1.py` | M(z) of `walk.py` against a direct sum over the momenta | 3 |
| `t2.py`, `t3.py`, `t4.py` | the operator Y (calligraphic in the paper) near coins with a point of type A_2 | 3 |
| `t5.py` to `t9.py` | the same near a symmetric A_3^- point; `t9.py` compares with (7.40) and (7.41) | 4 |
| `k3test.py`, `rank86.py`, `oddsphere_sign.py` | Section 8 of the paper; the last one is for Part 5C of the report | 5 |
| `type4_own.gp` | Section 13.3 of the paper, exact | 6 |
| `r1_example.py` | the example in remark R1 of the report | - |

`walk.py` and `ycal.py` are modules.
