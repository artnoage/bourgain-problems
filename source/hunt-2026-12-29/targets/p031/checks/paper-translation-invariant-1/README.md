# Programs of audit 1 of the paper

They belong to `AUDIT-PAPER-TRANSLATION-INVARIANT-SUBSPACES-1.md`. They are floating point computations and give numerical evidence only; no verdict depends on them. The numbers of statements are those of the paper. Python 3 with numpy and scipy. All files must be in one folder, because the other programs use `t1_induction_cyclic.py`.

| Program | What it tests | Output |
|---|---|---|
| `t1_induction_cyclic.py` | Lemma 2.2 and the induction of Proposition 3.2 in cyclic groups, with explicit matrices, complex scalars | `t1_output.txt` |
| `t2_induction_real.py` | Lemma 4.1 and Proposition 4.2 in cyclic groups, real scalars | `t2_output.txt` |
| `t3_growth.py` | one family of `t2_induction_real.py` for growing N, with two ways to choose the coordinates; the family is outside of the range of Lemma 2.2, and there the second way stops with an error | `t3_output.txt` |
| `t4_random_lemma.py` | Lemma 2.2 for random projections in its range | `t4_output.txt` |
| `t5_general_groups.py` | the same as the first program, in finite groups that are not cyclic | `t5_output.txt` |
