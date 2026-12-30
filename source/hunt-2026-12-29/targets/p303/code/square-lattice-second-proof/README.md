# Programs of `SQUARE-LATTICE-SECOND-PROOF.md`

Python with numpy, scipy, sympy, mpmath, python-flint. Only `cert16.py` belongs to the proof (Fact 2.2); `cert16b.py` is a second check of it. All other programs are numerical tests (Section R9). In the comments "the author" is the author of `SQUARE-LATTICE.md`, and Lemma 8.1, Section 9.2 and (9.4) are numbers of the first version of that note.
All programs were run again before the publication, with these commands (8 cores; times in seconds):

| command | result | time |
|---|---|---|
| `cert16.py` | order of Disc at 0: 4, degree 20, gcd of Disc/w^4 with its derivative modulo 1000000000061: degree 0 | < 1 |
| `cert16b.py` | the same with other formulas modulo 998244353 and 1000033; 16 different levels, smallest distance 0.133 | < 1 |
| `states.py` | table of the transitions (1.3); trace formula: no mismatch, largest trace -14 | < 1 |
| `gramcheck.py 5 20 4` | 20 coins, r = 8 to 16: the values of omega_-^2 and omega_+^2 agree, all predicted pairings agree (largest relative deviation 9e-13) | 60 |
| `cross.py 1 6` | crossings of pairs p, p^\* inside a component of G | 7 |
| `kink.py 11 1,3` | two crossings: b_k has a kink of the size of R, b_k + R does not | 26 |
| `jump.py 11 60` | 11 crossings. In the four cases with unchanged cyclic order and a resolved integer relation (norm -4 on both sides: coins 13, 26, 33, 59) the integers jump as predicted. In the other cases the relation was not resolved (coins 1, 42, 57) or two real levels had crossed before (coins 36, 40, 43, 46) | 104 |
| `lemmaF.py 5 2` | 25160 patterns, finite volume in 49 cases | 65 |
| `lemmaF.py 2 4` | 33951 patterns, finite volume in the same 49 cases. The four lines "VIOLATION" are the cases with one empty index and three double ones, which (3.6) excludes | 63 |
| `corner.py 1` to `corner.py 9` | the path towards the corner (tau = 1) stops at tau = 0.856, 0.758, 0.952, 0.882, 0.765, 0.704, 0.736, 0.853, 0.883; at each of these ends the chosen point p_i has reached the circle (modulus > 0.9998) in an O-phase, that is, at a fold | 45 to 90 each |
| `exits.py 101 1 8 0.5 8` | target reached | 8 |
| `exits3.py 102 2 8 0.5 8` | two targets reached | 73 |
