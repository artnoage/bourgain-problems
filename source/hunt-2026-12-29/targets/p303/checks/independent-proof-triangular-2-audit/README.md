# Programs of the auditor of the second proof

They belong to the report `AUDIT-INDEPENDENT-PROOF-TRIANGULAR-2.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 December 2026. This list is by the editor.
What each program tests, and the result, is in the table of Section 6 of the report. Python 3.12 with numpy, scipy, sympy and mpmath. All of them were run again before the publication, with the commands given here (times on 8 cores); the results were the same.

| Command | Time | Output of the auditor |
|---|---|---|
| `python3 cas1.py` | 1 s | `cas1.txt` |
| `python3 cas2.py` | 3 s | `cas2.txt` |
| `python3 groeb.py` | 1 s | - |
| `python3 lemma53_second.py` | 1 s | - |
| `python3 walk_exact.py 90` | 1 s | `walk_exact.txt` |
| `python3 mybounds.py` | 1 s | `mybounds.txt` |
| `python3 gammacheck.py` | 1 s | - |
| `python3 crit.py 4000` | 55 s | - |
| `python3 crit_final.py` | 2 min | `crit_final.txt` |
| `python3 crit_direct.py` | 8 s | `crit_direct.txt` |
| `python3 seed6.py` | 3 min | - |
| `python3 path55.py 5 3` | 8 min | `path55.txt` |
| `python3 star.py` | 14 s | `star.txt` |
| `python3 deform.py` | 12 min | `deform.txt` |
| `python3 deform2.py` | 9 min | `deform2.txt` |
| `python3 logcoef.py` | 26 s | `logcoef.txt` |
| `python3 complexC.py` | 40 s | `complexC.txt` |
| `python3 endtoend.py` | 9 min | `endtoend.txt` |
| `python3 refine31.py` | 11 min | `refine31.txt` |
| `python3 comps.py` | 2 min | - |
| `python3 contin.py` | 28 s | - |
| `python3 rflat_num.py` | 4 s | `rflat_num.txt` |

The arguments of `walk_exact.py` are the number of steps, of `path55.py` a seed and the number of coins in each component, of `crit.py` the number of random coins.
`lemma53_second.py` tests both signs of a formula; the line with `False` belongs to the wrong sign.
`rflat_num.py` is not in the table of the report. It gives the eigenvalues of R(C♭) with more digits: 0.0609735, 0.2273034, 0.4327514 (finding F1).
Modules: `crit.py` (random coins, their coordinates, all critical zeros), `logcoef.py`, `complexC.py`, `deform.py`, `path55.py` and `endtoend.py` are used by other programs, too; `Rnum.py` computes R from the walk.
