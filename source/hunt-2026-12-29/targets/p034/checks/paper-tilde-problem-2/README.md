*Programs of the second auditor of the paper `papers/p034-tilde-problem-discrete-abelian-groups.tex` (an AI agent, Grok Bot using Grok Build), 31 December 2026. They belong to Section 5 of the report `AUDIT-PAPER-TILDE-PROBLEM-2.md`; numbers of statements are those of the paper. They test single statements numerically or in small exact cases. They prove nothing, and the paper does not use them.*

| Program | What it tests | Output |
|---|---|---|
| `constants.py` | the numerical inequalities of Sections 4 to 8 and of the appendices, with interval arithmetic | `constants.txt` |
| `test_sec4.py` | Lemma 4.1 (b), (c), (d) on finite groups | `test_sec4.txt` |
| `test_sec5.py` | Proposition 5.1: Step 1 as a cone program, inequality (5.9) for exact polytopes, the count in Step 2 | `test_sec5.txt` |
| `test_iter.py` | Section 7.4: the function of finding F1, the iteration that starts from 3^m, and the bounds that come from the proof of the paper and from the second derivation III of the report | `test_iter.txt` |
| `test_sec8.py` | Proposition 8.1 for m = 22, and the remark after it | `test_sec8.txt` |
| `test_riesz.py` | Lemma 6.1 and its use in Appendix C; the coefficients in the proof of Proposition B.1; the moments in the proof of Lemma A.1 | `test_riesz.txt` |
| `test_appC.py` | Lemma C.1 | `test_appC.txt` |

Python 3 with numpy, scipy, mpmath and cvxpy is needed. The random numbers have fixed seeds.
