# Programs of audit 2 of the paper (`AUDIT-PAPER-DUNFORD-PETTIS-PLANE-2.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | What it tests | Output |
|---|---|---|
| `test_gluing.py` | Sections 3 to 6: Proposition 5.2, Lemma 6.1, (6.5), Lemma 6.2; exact positions, up to 8 levels | `gluing_0.txt`, `gluing_1.txt`, `gluing_2.txt` |
| `test_theoremS.py` | Theorem S with exact probabilities, `q=3` | `thmS.txt` |
| `run_S_q6.py` | the same with `q=4` | `thmS_q4.txt` |
| `test_chains.py` | Section 1 and Lemma 1 of Appendix R: cutting a closed polygon into chains (part 1), small random systems (part 2) | `chains_part1.txt`, `chains_part2.txt` |
| `test_random_whitney.py` | the constants in Section 6.A of the report | `whitney.txt` |
