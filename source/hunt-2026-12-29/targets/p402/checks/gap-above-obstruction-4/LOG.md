# Checks for the report AUDIT-GAP-ABOVE-OBSTRUCTION-4.md (31 December 2026)

Python 3.12.3, numpy 2.6.0, scipy 1.18.1. The first four programs are exact or purely combinatorial; the last two use floating-point
arithmetic. No program is part of a proof.

| program | what it tests | result |
|---|---|---|
| `windows_exact.py` | 3.2-3.4: divisibilities of K_\*, s_1, s_2, s_1', s_2' and the block lengths; L <= K_\*/100; room for the splittings; ranges of length <= 2L against the splittings; all inequalities in the proof of Proposition 3.1 from the two claims, for all extremal positions of the linking pairs; d=5..14, k=1,2,7, three choices of the sigma, two of K_\* | all 176040 hold (integers) |
| `ranges.py` | p-1=floor((d-2)/3), 3p-1<=d<=3p+1; the two thresholds agree for d>=5 exactly for d=5,6,8; three orthogonal (q+1)-dimensional subspaces of R^{d+1} exist iff q<=floor((d-2)/3); the examples of Section 0 and of the sheet text; Corollary 2: range not empty and below d/2; Corollary 3: case division; Corollary 4: delta<=floor((q-2)/3) iff q>=3ceil(delta)+2 | all hold (exact, d<=2000) |
| `algebra_exact.py` | integers modulo 2^61-1: Lemma 1.2(a); Lemma A of the audit for p=2, d=5..8 and p=3, d=8..11 with 0..p+1 common points and for tangent spheres; Lemma 1.4: dim (B+B_1)^perp=d-2p-1; each of (a), (b), (c) fails for d=3p+2 (explicit examples, p=1..6) | all hold |
| `order_check.py` | my own list of 54 inequalities between the exponents of (3.2) that are used in Sections 2-7, with places | none goes against the order (3.2) |
| `break_lemma14.py 4` | floating point: minimisation of the violation of the relations forbidden by Lemma 1.4, p=2, bounded boosts | d=5,6,7: minima >= 1.0 (a), 0.087 (b), 1.0 (c); d=8: about 1e-13, 1e-15, 1e-15 |
| `nonconc_check.py` | floating point, d=2: the geometric statement in my derivation of (3.1), 6662 pairs (S_1, epsilon) | ratios to epsilon^(1/4) bounded by 1.7 and 0.19 |
