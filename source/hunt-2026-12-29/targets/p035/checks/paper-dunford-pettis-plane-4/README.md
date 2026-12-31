# Programs of audit 4 of the paper (`AUDIT-PAPER-DUNFORD-PETTIS-PLANE-4.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | What it tests | Result |
|---|---|---|
| `t1_cut.py` | Appendix R, Lemma 1, on 60 random closed polygons | (i) to (iv) hold; distances at most `rho` (one arc) and at most `2 rho` (four arcs) |
| `t2_grids_squares.py` | the two dyadic grids for 20000 intervals in exact arithmetic; (4.1) and (4.2) of Appendix P | no failure; largest probability divided by `u`: 4.67 (claim: 8) |
| `t3_levels.py` | Appendix P, Lemma 3.1, on 400 random families with up to 7 levels and random sets `B_k` | no failure |
| `t4_crossing.py` | the crossing of the curves in Appendix P, Lemma 2.4, 6000 pairs | all pairs meet |
| `t5_charging.py` | Appendix P, Lemma 4.1(i), with `K_2 = 2` and `eps = 1/50` | the sum divided by `C_0` lies between 0.25 and 0.60 |
| `t6_phases.py` | the phases of Appendix P, 2.1, on 1026 points: (2.3), (6.1), the number of the exceptional scales | no failure |
| `t7_diff_notes.py` | comparison of the paper with the public notes, word by word. It needs the notes in a folder `notes/` and the audited version of the paper as `paper.tex` | see Section 9 of the report |

There are no files with the outputs; the results are those of Section 7 of the report.
