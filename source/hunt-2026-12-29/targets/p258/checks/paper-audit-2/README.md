# Programs of the second audit of the paper (`AUDIT-PAPER-2.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf` and of the report. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `num3.py` | `num3.txt` | A: claim (\*) of Section 6.1 for 8 potentials and 5 values of η; B: Boole's identity for one matrix; C: the integrals of Section 6.2 for 12 barriers; D: the explicit barrier of μ for K = 4, m = 2 | Sections 6.1, 6.2 and 7 |
| `num4.py` | `num4.txt` | Proposition 4.2 for one barrier with K = 12 and m = 1, 2, 3, 4: the measure of the set of energies without growth | Section 7 |

There are no programs here for the other tests of Section 7 of the report (Lemmas 3.1, 4.1, 4.3 and 4.4, Corollary 3.2).

The programs need no arguments; they use NumPy and SymPy. The auditor kept no outputs. The text files are the outputs of new runs on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0, SymPy 1.14.0; 12 s and 100 s). They agree with the numbers in Section 7 of the report.
