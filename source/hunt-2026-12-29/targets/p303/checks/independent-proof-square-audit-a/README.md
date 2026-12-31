# Programs of auditor A

They belong to the report `AUDIT-INDEPENDENT-PROOF-SQUARE-A.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 December 2026. This list is by the editor.
Python 3.12 with numpy, scipy and mpmath.

| Command | What it tests | Section of the report | Time |
|---|---|---|---|
| `python3 qw.py` | (module) all critical points of a coin in the sense of 0.3; the calculation at its end counts them for 12 random coins | 6 | 2 min |
| `python3 msc.py` | (1.4), (1.5) at all 26 critical energies of three random coins | 6 | 2 min |
| `python3 test_pairlog.py` | (1.4), (1.5) for two critical points with the same energy, classes (A), (B), (C0), (C0') | 6 | 3 min |
| `python3 type2.py` | M is analytic at a coin with a two-dimensional kernel without a balanced vector; the last lines are for a Dirac coin, where it is singular | 6 | 25 min |
| `python3 Ranal.py` | Theorem 1: Chebyshev coefficients of R(C(t)) on a segment in W | 6 | 5 min |
| `python3 direct_walk.py 800` | R(C) from the walk itself (800 steps) against (0.3) | 6 | 4 min |
| `python3 test_cubic.py` | (2.3), (2.4) with 60 digits | 6 | 5 s |
| `python3 walls.py` | coins on the walls: conormals of Lemma 2.3 by finite differences, critical points on the two sides of a fold wall | 6 | 2 min |
| `python3 dirac.py` | Part 3: 2000 random planes, the third critical point on f=0, a second double eigenvalue implies H_D=0 | 6 | 2 s |
| `python3 walk.py 3` | Lemma 3.4: 3000 random paths (the argument is the seed of the random numbers) | 6 | 8 s |
| `python3 walk2.py 100 124` | walks on Dirac walls to the first further event C_1, and the walls near C_1; seeds 100 to 123, 8 processes | 6 | 20 min |
| `python3 fcheck.py` | the walks of `walk2c.txt`: f/\|w\|^2 at the event; it is 0 only for a third point at the Dirac energy | 6 | 1 s |
| `python3 chk41.py` | (4.1), (4.3) for random K | 5, 6 | 1 s |
| `python3 p4check.py` | classes of 2.4 and Lemma 4.2; the nine coins of 8.2 and 8.5: all critical points with energy 0 | 6, 7.4 | 3 min |

Outputs of the auditor: `direct_walk.txt`; `ranal.txt`; `walk2.txt` (seeds 100 to 123), `walk2b.txt` (six of these seeds with a finer path), `walk2c.txt` (seeds 200 to 230, and 119), `walk3.txt` (seeds 204, 226 and 230 with `walk3.py`, which is `walk2.py` with a finer search). `walk2_again.txt` is our own run of the published `walk2.py`.
In `walk2.py` and `walk3.py` the third and the fourth argument are the numbers of steps on the path and on the small circle, the fifth one is a list of seeds that replaces the first two arguments.
The programs were run again before the publication; the numbers are those of the report, with two exceptions. (1) In our run of `test_pairlog.py` one of the eight coins, of class (C0) with small Hessian determinants, gave the relative error 6e-5 at the radius 0.0015 of the program, but 2e-7 at 0.0005 and 5e-10 at 0.00015: this is the truncation of the expansion, not a deviation from (1.5). (2) `walk2.txt` and `walk2b.txt` were written by earlier versions of `walk2.py`; events in them whose `mingap` is not small are errors in the numbering of the critical points, which the published version skips. Our run gives the same first event for 20 of the 24 seeds. For the seeds 117 and 122 it finds a third point at the Dirac energy, as `walk2b.txt` does, for 119 a fold, as `walk2c.txt` does, and for 118 an equality of two other energies; there the finer path in `walk2b.txt` finds an earlier event, a third point at the Dirac energy. All first events are of the three types named in the report.
Module: `fastM.py` (M(s;C), faster than `msc.py`).
