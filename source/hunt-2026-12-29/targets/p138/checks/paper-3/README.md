# Programs of the third audit of the paper (`AUDIT-PAPER-3.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p138-invariant-measure-smooth-functions-nls-circle.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `exponents.py` | `exponents-output.txt` | 93 inequalities between the exponents of Sections 5 to 10 and 13, in rational arithmetic | Section 6 |
| `lemma81_lp.py` | `lemma81-output.txt` | the two exponents of Lemma 8.1 by a search over the positions and the sizes of the letters | Section 4 (b), number 2 |
| `m0_check.py` | `m0_check-output.txt` | how large m_0 has to be for δ_n K_(n+1) ≥ m_(n+1) for all n, for the case (β) of Lemma 7.1, and for (13.6) | Section 4 (b), number 4, and (e), number 4 |
| `test_section7.py` | `test_section7-output.txt` | the identities in Lemmas 7.1 and 7.2 for 6226 vectors, and the norm of the matrix (1/d_hj) | Section 8 |
| `test_section10_13.py` | `test_section10_13-output.txt` | the mixture in Section 13.1, Lemma 13.1, the determinant in Lemma 10.1, and (7.2) | Section 8 |
| `resonant_model.c`, `res_run.sh`, `res_eval.py` | `experiments-summary.txt` | the resonant terms of order four and six for random data | Section 8, the first table |
| `res_distance.py` | `res_distance-output.txt` | the distance of these data from the resonances, compared with first order perturbation theory | Section 8 |
| `nls.c`, `mc_run.sh`, `mc_eval.py` | `experiments-summary.txt` | the Galerkin system with \|n\| ≤ 3 for random data | Section 8, the second table |

```
python3 exponents.py; python3 lemma81_lp.py; python3 m0_check.py; python3 test_section7.py; python3 test_section10_13.py
gcc -O2 -o resonant_model resonant_model.c -lm; mkdir res; bash res_run.sh; python3 res_eval.py; python3 res_distance.py
gcc -O2 -o nls_fast nls.c -lm; mkdir mc; bash mc_run.sh; python3 mc_eval.py
```

The programs of the first line were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0; `lemma81_lp.py` 105 s, each of the others less than 30 s). Their text files are the outputs of these runs; they agree with the outputs of the auditor, who kept none for `m0_check.py`. Of the simulations those with ε = 10^(-2), 10^(-3), 10^(-4) and those with A = 4·10^(-3), 10^(-3) were repeated, too. They gave the numbers of the auditor, up to small differences at ε = 10^(-2), where a few solutions with a large oscillation depend on rounding errors. The runs with the smaller values of ε and A, which take some hours, were not repeated. `experiments-summary.txt` and `res_distance-output.txt` are the outputs of the auditor.
