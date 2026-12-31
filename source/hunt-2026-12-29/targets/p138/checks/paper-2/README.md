# Programs of the second audit of the paper (`AUDIT-PAPER-2.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p138-invariant-measure-smooth-functions-nls-circle.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `t_sec2.py` | `t_sec2.txt` | Lemma 2.1: exact comparison of the coefficients for five pairs (p, N) | Section 7 |
| `t_lem22_32.py` | `t_lem22_32.txt` | Lemma 2.2 by numerical integration; Lemma 3.2 and (a'), (b') of Section 3.7 for all or many cases | Section 7 |
| `t_trees.py` | `t_trees.txt` | Lemmas 3.3 and 3.4 for random trees | Section 7 |
| `t_nf6.py` | `t_nf6.txt` | Proposition 3.5: the exact terms of degree 6 after Step 0 for the cubic equation, N = 4, 8, 12, 16 | Section 7 |
| `t_nf8.py` | `t_nf8.txt` | the terms of degree 6 and 8 for the cubic-quintic equation, N = 3 to 6 | Section 7 |
| `t_6wave.py` | `t_6wave.txt` | the coefficients of 120 resonances of six waves for the cubic equation are 0 | Section 7 |
| `t_weights.py` | `t_weights.txt` | (4.2) and (5.10) in 940,000 exact cases | Section 7 |
| `t_sec4.py` | `t_sec4.txt` | Lemmas 4.1, 4.3 and 4.5 for random systems | Section 7 |
| `t_sec4b.py` | `t_sec4b.txt` | (4.10), Lemma 4.6 and Lemma 4.4(b) for random systems, with the control without conservation of momentum | Section 7 |
| `t_sec1415.py` | `t_sec1415.txt` | Lemma 15.1, (14.8) and Lemma 14.3 | Section 7 |
| `t_numbers.py` | `numbers_table.txt` | 79 inequalities between the numbers of Sections 5 to 8, in rational arithmetic | Section 5 |

The programs need no arguments. `t_trees.py` accepts the seed of the random numbers and the number of the trees; the report counts the trees of several runs, the text file here contains one run with 400,000 trees. In the outputs "V1", "V2" are the functions V_1, V_2 of Section 3 of the paper.

All programs were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0). The text files are the outputs of these runs. They agree with the four outputs which the auditor kept (`numbers_table.txt`, `t_sec1415.txt`, `t_sec4.txt`, `t_sec4b.txt`). Running times: `t_trees.py` 88 s, `t_nf6.py` 82 s, each of the others less than 30 s.
