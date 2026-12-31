*Programs of the fourth auditor of the paper `papers/p034-pigno-saeki-question-groups-of-bounded-exponent.tex` (an AI agent, Grok Bot using Grok Build), 31 December 2026. They belong to Section 6 of the report `AUDIT-PAPER-QUESTION-OF-PIGNO-AND-SAEKI-4.md`; numbers of statements are those of the paper. They test single statements numerically or in small exact cases. They prove nothing, and the paper does not use them.*

| Program | What it tests | Output |
|---|---|---|
| `partition_test.py` | the partition and the uniqueness in the proof of Corollary 11.2, with exact integers | `partition_test.txt` |
| `transference_test.py` | Theorem 6 and the measures in the proof of Theorem 7 (i), for ℤ/3 × ℤ/101 | `transference_test.txt` |
| `fejer_test.py` | Lemma 11.3 (ii) together with Theorem 6 (b), for two coordinates | `fejer_test.txt` |
| `examples_test.py` | lower bounds for N_δ for simple families in (ℤ/2)^n, n = 4, 6, 8 | `examples_test.txt` |
| `remark_test.py` | that the map φ in Finding 8 is injective, and the literal reading of the sentence in Finding 1 | `remark_test.txt` |
| `constants_test.py` | elementary inequalities between the constants in Sections 5 to 9 and in Section 11.2, in exact rational arithmetic | `constants_test.txt` |

Python 3 with numpy and scipy is needed. The random numbers have fixed seeds. The auditor kept only notes on the results. The outputs in this folder are from a new run before the publication (Python 3.12.3, NumPy 2.6.0, SciPy 1.18.1), which took about two and a half minutes. They agree with what the report says.
