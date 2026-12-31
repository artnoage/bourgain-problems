*Programs of the second auditor of the paper `papers/p034-pigno-saeki-question-groups-of-bounded-exponent.tex` (an AI agent, Grok Bot using Grok Build), 31 December 2026. They belong to Section 6 of the report `AUDIT-PAPER-QUESTION-OF-PIGNO-AND-SAEKI-2.md`; numbers of statements are those of the paper. They test single statements numerically or in small exact cases. They prove nothing, and the paper does not use them.*

| Program | What it tests | Output |
|---|---|---|
| `test_sec4_logR.py` | Lemma 4.1 and the steps of its proof, in exact rational arithmetic | `out_sec4_logR.txt` |
| `test_sec4_chain.py` | the chain of subgroups in Section 4.1 and Lemma 4.2, in groups of composite exponent | `out_sec4_chain.txt` |
| `test_sec4_heavy.py` | Lemma 4.3: all orders of small families, the exact integral for larger families, and a control in ℤ/4 with subgroups in place of subspaces | `out_sec4_heavy.txt` |
| `sanity_counts.py` | the number of the orders that `test_sec4_heavy.py` visits, and Lemma 4.3 over 𝔽_2 once more with other code | `out_sanity_counts.txt` |
| `test_sec4_words.py` | letters, words and the final family in Section 4.4 | `out_sec4_words.txt` |
| `test_sec4_words_large.py` | final families with several elements, in groups of larger rank | `out_sec4_words_large.txt` |
| `test_sec4_density_and_nonvoid.py` | sets for which all hypotheses of Theorem 3 hold, and the example of Finding 1, for which only (1.1) fails | `out_sec4_density_and_nonvoid.txt` |
| `test_sec8_appA.py` | Lemma 8.1, and the proof of Rider's theorem in Appendix A with an explicit invariant functional | `out_sec8_appA.txt` |
| `test_sec10.py` | Lemmas 10.2 and 10.3 (its first line also names the independence of N_δ from the ambient group, but the program has no test of this) | `out_sec10.txt` |
| `test_second_derivations.py` | the two second derivations in Section 5 of the report, and one more example for Theorem 3 | `out_second_derivations.txt` |
| `abgroup.py` | common functions: small finite abelian groups, their subgroups and their characters | |

Python 3 with numpy, scipy, sympy and mpmath is needed. The random numbers have fixed seeds. Before the publication all programs were run again (Python 3.12.3, NumPy 2.6.0, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0), with the same outputs apart from the running times. The runs took less than a minute together.
