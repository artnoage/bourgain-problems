# Programs of the second audit of the paper on the second proof (`AUDIT-SECOND-PAPER-2.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p138-invariant-measure-nls-circle-second-proof.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `exact_scales.py` | `exact_scales.txt` | Lemma 4.1 and Lemma 5.1 at all break points of the piecewise linear functions, for the steps i < 80, and the inequalities between the exponents of Sections 8 to 11, in rational arithmetic | Part 5 |
| `uniform_i.py` | `uniform_i.txt` | from which λ_0 on the inequalities with a factor like (i+2)^2 or a power p_i hold for all steps i (the latter for C_1 = 10, 300 and 1000) | Parts 3 and 10 |
| `lemma52.py` | `lemma52.txt` | Lemma 5.2(b) and (c) for θ = 1/100 and 310 random or constructed vectors k with modes of more than 3000 digits | Part 10 |
| `pairing.py` | `pairing.txt` | the steps (i) to (iii) of the second derivation of Lemma 5.2(c), for θ = 1/100 with modes of up to about 2300 digits, and for θ = 1/3 | Parts 10 and 11.2 |
| `majorants.py` | `majorants.txt` | Lemma 6.1 and Lemma 6.3 for 1500 random frames in one to three modes, in rational arithmetic, with the control in which the order is taken in y instead of z | Part 10 |
| `normalform5.py` | `normalform5.txt` | five modes, f(y) = by + cy^2: Lemma 3.1, the first step (Section 8.4), and the resonant terms of degree 6 after it, in exact arithmetic | Part 10 |
| `integrable_check.py` | `integrable_check.txt` | for the cubic equation the coefficient of the resonance 2e_(-1) + e_2 - 2e_1 - e_(-2) after the first step is 0 for N = 3, …, 8, as the integrability of the full equation demands | Part 10 |
| `two_steps.py` | `two_steps.txt` | five modes, f(y) = y + y^2, λ_0 = 2000: all monomials through the steps -1, 0 and 1, in the leading order of the Lie series, with the sizes compared with the bounds of the paper | Part 10 |
| `lemmas62_72.py` | `lemmas62_72.txt` | Lemma 6.2(a), (b) and the stronger form in Part 11.1 of the report for 150 random pairs (F, G) with exact brackets, and the comparison of the coefficients in the proof of Lemma 7.2 | Part 10 |
| `lemmas7_10.py` | `lemmas7_10.txt` | Lemma 7.1, Hardy's inequality (9.2), and (10.3), (10.4) for random data | Parts 6 and 10 |
| `energy_sum.py` | `energy_sum.txt` | the change of E in the first step for random data and N = 5, 10, …, 160, compared with the sum of the changes of the single terms I_n/a_n | Part 10 |
| `flow_test.py` | `flow_a.txt`, `flow_b.txt`, `flow_c.txt` | simulation of the truncated equation with f(y) = y + y^2: the changes of E and of the actions for N = 4, 8, 16, 32, 64 and times up to 60 | Part 10 |
| `mc_test.py` | `mc_test.txt` | the same for 200 random initial values, θ = 0.45 and 0.01, N = 4, 8, 16 and λ_0 = 1, 2, 3, times up to 60 (for N = 16 up to 30) | Part 10 |

```
for f in exact_scales uniform_i lemma52 pairing majorants normalform5 integrable_check two_steps lemmas62_72 lemmas7_10 energy_sum mc_test; do python3 $f.py > $f.txt; done
python3 flow_test.py 1.5 0.45 60 2 4,8,16,32,64 > flow_a.txt
python3 flow_test.py 2.5 0.45 60 2 4,8,16,32,64 > flow_b.txt
python3 flow_test.py 2.5 0.01 60 2 4,8,16,32 > flow_c.txt
```

`two_steps.py` and `integrable_check.py` read `normalform5.py`, and `lemmas62_72.py` reads `majorants.py`, so these programs have to be in the same folder. `AUDIT.md` in the first line of `lemmas62_72.py` is the report `AUDIT-SECOND-PAPER-2.md`. Two outputs name other bounds than the report. In the line of `two_steps.txt` for F_{-1} the bound -0.2 is the one for inner modes, but at the step -1 all modes are outer, and the bound is -0.1. `pairing.txt` names the bound 8 for (ii) and (iii), and the report proves 4.

All programs were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0, mpmath 1.3.0 with gmpy2 2.3.2). The outputs in this folder are those of the new runs. They agree with the outputs of the auditor, who kept none of `two_steps.py`; the numbers of this program agree with the table in Part 10 of the report.
