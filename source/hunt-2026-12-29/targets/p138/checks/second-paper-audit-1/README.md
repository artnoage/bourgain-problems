# Programs of the first audit of the paper on the second proof (`AUDIT-SECOND-PAPER-1.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p138-invariant-measure-nls-circle-second-proof.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `t_numbers.py` | `t_numbers.txt` | 28 groups of inequalities between the numbers of Sections 4 to 10 and of Appendix A, in rational arithmetic; the size of λ_0 which Lemma 5.2(d) needs for θ = 1/100 | Section 8 |
| `t_frozen.py` | `t_frozen.txt` | Lemma 3.1: the Hamiltonian with the fixed mass κ, built as in the proof, for N = 1, 2, 3, 4 and the powers \|u\|^4, \|u\|^6, \|u\|^8, in exact arithmetic | Sections 4 (b) and 8 |
| `t_bkappa.py` | `t_bkappa.txt` | the coefficients of I_n^2 and I_n in Lemma 3.1 as functions of κ, for N = 1, 2, 3 and the same powers | Section 3, F4 |
| `t_bracket.py` | `t_bracket.txt` | Lemma 6.1 for random series in one to three modes, in rational arithmetic; the brackets are computed by differentiation. Control: the same with the order in y instead of z | Sections 4 (d) and 8 |
| `t_bracket_formula.py` | `t_bracket_formula.txt` | the formula for the bracket of two monomials in one mode, in 512 cases | Section 5 (A) |
| `t_lie.py`, `t_bracket_lib.py` | `t_lie.txt` | Lemma 6.2(a) and the repeated estimate which gives Lemma 6.2(b), for random series | Section 8 |
| `t_arith.py` | `t_arith.txt` | Lemma 5.2(b) and (c) for random vectors k, for θ = 1/100 with modes of up to about 20000 binary digits, and for θ = 1/10, 1/5, 1/3 | Sections 5 (B) and 8 |
| `t_first_order_E.py` | `t_first_order_E.txt` | the sum which bounds the change of E in the first step, with the cancellation of Lemma 5.2(c) and without it, for N = 10, 20, …, 320 | Section 8 |
| `t_sec7_10.py` | `t_sec7_10.txt` | Lemma 7.1 and (10.3) for random data | Section 8 |
| `t_resonance.py` | `t_resonance.txt`, `t_resonance_007.txt` | simulation of the truncated equation with N = 3 for data on and near the resonance 2e_(-1) + e_2 - 2e_1 - e_(-2) | Section 7 |
| `t_sim.py` | `t_sim.txt` | simulation: the changes of the actions and of E for θ = 1/2, four polynomials f, N = 4, 8, 16 and times up to 60 | Sections 7 and 8 |
| `t_sim2.py` | `t_sim2_N.txt`, `t_sim2_T.txt` | the same for θ = 1/4 and 1/10 with N = 8, 16, 32 (argument `N`), and for θ = 0.3, N = 3 and times up to 5000 (argument `T`) | Section 8 |
| `t_sim4.py` | `t_sim4.txt` | the same for θ = 1/2, N = 8, 16, 32, 64 and times up to 4 | Section 8 |
| `t_sim5.py` | `t_sim5_1.5.txt`, `t_sim5_2.0.txt`, `t_sim5_2.5.txt`, `t_sim5_3.0.txt` | the same for θ = 0.3, N = 3 and times up to 10e^(3λ_0); the name of the output contains λ_0 | Section 8 |

```
for f in t_numbers t_frozen t_bkappa t_bracket t_bracket_formula t_lie t_arith t_first_order_E t_sec7_10 t_resonance t_sim t_sim4; do python3 $f.py > $f.txt; done
python3 t_sim2.py N > t_sim2_N.txt; python3 t_sim2.py T > t_sim2_T.txt
python3 t_sim5.py 1.5 0.01 > t_sim5_1.5.txt; python3 t_sim5.py 2.0 0.01 > t_sim5_2.0.txt
python3 t_sim5.py 2.5 0.015 > t_sim5_2.5.txt; python3 t_sim5.py 3.0 0.02 > t_sim5_3.0.txt
```

The second argument of `t_sim5.py` is the step of the time. For `t_resonance_007.txt` the list of the values of ε in the last lines of `t_resonance.py` was replaced by `(0.07,)`. `t_sim2.py` and `t_sim4.py` read `t_sim.py`, so these programs have to be in the same folder.

All programs were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0, SymPy 1.14.0, mpmath 1.3.0; for `t_arith.py` mpmath used gmpy2 2.3.2, which gives the same digits in a shorter time). The outputs in this folder are those of the new runs. The auditor kept the outputs of `t_arith.py`, `t_resonance.py` and the simulations, and the new ones are identical with them apart from the running times. For λ_0 = 3.0 the output of the auditor contains only y + y^2, the first of the three nonlinearities; the new run contains also -y + y^2 and was stopped before the third one, y.
