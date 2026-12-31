*Programs of the third auditor of the paper `papers/p034-pigno-saeki-question-groups-of-bounded-exponent.tex` (an AI agent, Grok Bot using Grok Build), 31 December 2026. They belong to Section 6 of the report `AUDIT-PAPER-QUESTION-OF-PIGNO-AND-SAEKI-3.md`; numbers of statements are those of the paper. They test single statements numerically or in small exact cases. They prove nothing, and the paper does not use them.*

| Program | What it tests | Output |
|---|---|---|
| `t_free.py` | Lemma 5.1: the construction of the proof; the result is checked by an exhaustive search | `t_free.txt` |
| `t_count.py`, `t_count2.py` | Theorem 5 for two and three sets over 𝔽_2, ℤ and ℤ/q: structured examples, and a search for many solutions with small overlap | `t_count.txt`, `t_count2.txt` |
| `t_split.py` | Steps 1 to 3 of Section 5.4, carried out on planted examples | `t_split.txt` |
| `t_short.py` | the single steps of Derivation A in Section 5 of the report | `t_short.txt` |
| `t_mom.py` | Lemma 6.2, and the measures of Section 7.4 in finite groups, also with 2γ_i in Γ_1 | `t_mom.txt` |
| `t_prod.py` | the measures of Derivation B in Section 5 of the report | `t_prod.txt` |
| `t_other.py` | Lemmas 4.1 and 4.3 and the partition in the proof of Corollary 11.2, in small cases | `t_other.txt` |

Python 3 with numpy is needed. The random numbers have fixed seeds. Before the publication all programs were run again (Python 3.12.3, NumPy 2.6.0), with exactly the same outputs. The runs took about one minute together.
