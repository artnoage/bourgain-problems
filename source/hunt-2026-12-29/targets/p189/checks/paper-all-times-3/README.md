# Programs of the third audit of the paper (`AUDIT-PAPER-ALL-TIMES-3.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | What it tests | In the report |
|---|---|---|
| `exponents.py` | all exponents of Sections 9 and 10 and of Appendix B with their margins, in rational arithmetic | Section 4 |
| `second_derivation_exponents.py` | the exponents of the second derivation of the measure of the set G | Section 6.1 |
| `lemma_tests.py` | (B.3), (B.7), Lemmas 21 and 25 for random series with three sites | Section 5 |
| `lemma19_test.py` | the inequality in the proof of Lemma 19 for random series with three sites | Section 5 |
| `lemma24_b13.py` | (B.13) and Lemma 24(b) | Section 5 |
| `lemma16_test.py` | Lemma 16 for random potentials on 41 sites | Section 5 |
| `nls_frequencies.py` | (1.8) and the effect of the parameters v on the frequencies, for 7 sites | Section 5 |
| `kam_toy.py` | the iteration of Appendix B for three modes, with and without a resonance | Section 3 (g) |

The programs use NumPy and SciPy. All outputs are in `results.txt`:

```
sh run_all.sh > results.txt
```

The programs were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0, SciPy 1.18.1; about five minutes). The output is the same as that of the auditor.
