# Programs of the first audit of the paper (`AUDIT-PAPER-ALL-TIMES-1.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `check_sec3_identities.py` | `check_sec3_identities.txt` | (3.4) to (3.7), the division rule and the comparison of the coefficients in Step 2(b) of the proof of Lemma 4, for seven patterns, in rational arithmetic | Sections 3 (c) and 5 |
| `check_sym.py` | `check_sym.txt` | the Jacobian in Lemma 1 for n = 2, …, 5; Lemma 27 for d = 1, …, 4; the degrees in Lemma 28; the example of period 2 after Lemma 4; the characteristic polynomial of the four sites in Remark 3 of Section 11.4 | Sections 3 (b), 3 (d) and 5 |
| `check_second_derivations.py` | `check_second_derivations.txt` | the formulas of the two second derivations: (A) in rational arithmetic, (B) in floating point | Sections 4 and 5 |
| `lemma18.py` | `lemma18.txt` | Lemma 18: the probability that an integer combination of two, three or four eigenvalues is at most η, for chains with 6 to 16 sites and squares with 2 to 4 sites on a side | Section 5 |
| `grad.py` | `grad.txt` | Lemmas 4 and 33: the smallest value of the largest partial derivative of such a combination, for the same kind of boxes | Section 5 |
| `remark3.py` | `remark3.txt` | Remark 3 of Section 11.4: the smallest gradient for four sites in a larger box | Section 2, finding F2 |
| `dnls_actions.py` | `dnls_actions.txt` | the change of the actions of solutions of the discrete equation on 81 sites up to the time 3·10^5 | Sections 3 (f) and 5 |

```
python3 check_sec3_identities.py; python3 check_sym.py; python3 check_second_derivations.py
python3 lemma18.py; python3 grad.py; python3 remark3.py
python3 dnls_actions.py 3e5 96
```

The arguments of `dnls_actions.py` are the time and the number of the pairs (V, z). `grad.py` imports `lemma18.py`. The programs use NumPy, SciPy, SymPy and Numba.

In `lemma18.txt` every line belongs to one pattern of coefficients; the seven numbers are the probabilities for η = 10^(-1), …, 10^(-7), and "min" is the smallest value in the sample.

All programs were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0, Numba 0.68.1). The text files are the outputs of these runs. The auditor kept the outputs of `check_second_derivations.py`, `lemma18.py` and `dnls_actions.py`; they are the same, except for the running times in brackets. For the other programs no output was kept; the new outputs agree with the numbers in the report. Running times (with other programs at the same time): `dnls_actions.py` 34 minutes with four threads, `remark3.py` 14 minutes with one thread (`OMP_NUM_THREADS=1`; with several threads it is much slower), `lemma18.py` and `grad.py` a little more than one minute each, the others a few seconds.
