# Programs of the first audit of the paper (`AUDIT-PAPER-1.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p138-invariant-measure-smooth-functions-nls-circle.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `t1_lemma151.py` | `t1_lemma151.txt` | Lemma 15.1 for 374,837 random reduced monomials of degree 4, 6 and 8 and three families of convex functions | Section 6 |
| `t2_lemma143.py` | `t2_lemma143.txt` | Lemma 14.3: the worst configurations for log c < 100 | Section 6 |
| `t5_lemma143_long.py` | `t5_lemma143_long.txt` | the same for log c up to 10^8 | Section 6 |
| `t4_quartic.c` | `t4_quartic.txt` | the sum (15.11) for r = 4 with the cancellation (S) and without it (S'), for \|n\| ≤ N, N = 8, 16, …, 512 | Section 6 |
| `t3_sim.c`, `run3.sh`, `run5.sh` | `o3_*.txt`, `o5_*.txt` | Galerkin systems of the cubic-quintic equation: the oscillation of the quadratic form on [0, T] for Gaussian data | Section 6, the table |

The names of the outputs of the simulations contain N and A. `o3` belongs to the variances A⟨n⟩^(-4), `o5` to the variances A/W; `defoc` and `foc` mean the sign + and - of the cubic term.

```
python3 t1_lemma151.py
python3 t2_lemma143.py
python3 t5_lemma143_long.py
gcc -O2 -fopenmp -o t4 t4_quartic.c -lm
for k in 0 1; do for M in 4 10; do ./t4 $M $k; done; done
gcc -O2 -o t3_sim t3_sim.c -lm
bash run3.sh
bash run5.sh
```

All programs except the simulations were run again on 31 December 2026, before the publication (Python 3.12.3, gcc 13.3.0; together less than one minute). The outputs of `t4_quartic.c` and `t5_lemma143_long.py` are the same as those of the auditor; for the first two programs he kept no outputs, and the text files are those of the new runs. Of the simulations only the one with N = 32, A = 10^(-3) in `run3.sh` was repeated; it gave the same numbers, except for the rounding error in the last column. The other files `o3_*.txt` and `o5_*.txt` are the outputs of the auditor.
