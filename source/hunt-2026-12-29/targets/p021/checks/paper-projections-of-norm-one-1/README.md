# Programs of audit 1 of the paper (`AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-1.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p021-projections-of-norm-one-h-infinity.pdf` and of the second derivations in the report. They are evidence, not proof, and the paper does not use them. They need numpy.

| Program | What it tests | Output |
|---|---|---|
| `test_lemma32.py` | the estimates (3.4) and (3.5) in the proof of Lemma 3.2, for `k = 1` and one operator | `test_lemma32.txt` |
| `test_sec7.py` | the functions of Section 7.1 (1) and (2) of the paper: their sup norms, and the limits at the points `2^i` | `test_sec7.txt` |
| `test_BW.py` | the report, Section 5.3 (one level of the construction), and Section 5.4 (the limits of the Blaschke products) | `test_BW.txt` |
| `test_B_levels.py` | the report, Section 5.3: the complete construction with four levels of the weight and small parameters | `test_B_levels.txt` |

The results are described in Section 7 of the report.
