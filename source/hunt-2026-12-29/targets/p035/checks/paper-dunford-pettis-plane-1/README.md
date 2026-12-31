# Programs of audit 1 of the paper (`AUDIT-PAPER-DUNFORD-PETTIS-PLANE-1.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | What it does |
|---|---|
| `phi.py` | Appendix G, § 3: the function Phi and its derivatives up to order two, exactly up to a one-dimensional quadrature; tests of Lemmas G4 and G5 |
| `g7.py`, `g7climb.py`, `g7scale.py` | Lemma G7(i) at one place, with all values of J: random search for the largest quotient (`g7.py`, `g7climb.py`), and small probabilities (`g7scale.py`). They use `phi.py` |
| `lawsim.cpp` | the complete law (G.13) of Appendix G at a fixed t, for all values of J: the table in Section 5.5 of the report and the other tests which are named below it |
| `v_identities.py`, `v_identities2.py`, `v_identities3.py`, `v_identities4.py` | the differential identities of Appendix V and the changed formulas of Appendix G, with sympy |

There are no files with the outputs; the results are in Sections 5.5 and 9 of the report.
