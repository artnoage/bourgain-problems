# Programs of auditor C

They belong to the report `AUDIT-INDEPENDENT-PROOF-SQUARE-C.md`, two folders above. The AI agent that wrote the report (Grok Bot using Grok Build) wrote them, too, 30 December 2026. This list is by the editor.
Python 3.12 with numpy, mpmath, gmpy2, sympy and python-flint. `table85.py`, `real63.py`, `real63_ext.py`, `coin_test2.py`, `coin_test2b.py`, `coin_test3.py`, `minre.py` start 8 processes.

| Command | What it tests | Section of the report | Time |
|---|---|---|---|
| `python3 beta_identity.py` | second proof of (6.4), (6.5) with Beta integrals (computer algebra) | I.4 | 1 s |
| `python3 testA_loop.py` | (6.4), (6.5) for three model functions, 30 digits | I.5 | 24 s |
| `python3 testA2.py` | second turn of t, (6.7), 𝓡 is holomorphic in L | I.5 | 70 s |
| `python3 testB1.py` | (6.14) to (6.16) in 4×4 models, Case I | I.5 | 2 s |
| `python3 testB2.py` | (6.16) to all orders of the table; (6.17) to (6.19), Case II | I.5 | 2 s |
| `python3 testC1.py` | the bounds (6.9), (6.10) | I.5 | 1 s |
| `python3 testC2.py` | Proposition 6.3 in exact 4×4 models, real t | I.5 | 2 min |
| `python3 testC3.py` | Proposition 6.3 for L+2πin with large n | I.5 | 6 min |
| `python3 coin_test1.py` | six coins of Lemma 4.2: critical points, types, energies, (6.3) | I.6 | 1 s |
| `python3 coin_test2.py` | M(s;C_0) near s=0 for these coins: (1.4), (6.2), (6.3) | I.6 | 31 s |
| `python3 coin_test2b.py` | the same for [SS+] and [EE-] with a smaller radius | I.6 | 54 s |
| `python3 minre.py` | Re D_0-1/2 for the eight coins of 8.5 | I.6 | 3 min |
| `python3 coin_test3.py` | (6.1) at t≠0 for coins near [SS+], [EE+], [B>], [C+] | I.6 | 3 min |
| `python3 real63.py 'B>,10' 'SS-,10' 'C+,10' 'EE-,9' 'SS+,9' 'C-,9'` | Proposition 6.3 on real pair walls, 8 processes. Output: `real63_long.txt` | I.6 | 39 min |
| `python3 real63_ext.py 'EE-,9' 'SS+,9' 'SS-,9' 'B>,9'` | the same with the next term of the expansion subtracted. Output: `real63_ext.txt` | I.6 | - |
| `python3 real63_ext.py 'EE-,11'` | the same for smaller t. Output: `real63_ext2.txt` | I.6 | - |
| `python3 my_phi_table.py` | exact: the table for Φ_3, Φ_4, Φ_5 in 8.4 | II.4 | 1 s |
| `python3 phi_numeric.py` | this table against P_1 in 4×4 models | II.4 | 9 s |
| `python3 local_c0.py` | the local data of 8.4 for [C±] against the periods of the true a_j(s,t) | II.5 | 8 s |
| `python3 local_c0b.py` | finding F7: constant and moving frame | II.5 | 23 s |
| `python3 table85.py C+ C- SS-` | the table of 8.5 from the formulas of Part 6. Output: `table85_1.txt` | II.6 | 49 s |
| `python3 table85.py SS+ EE+ EE- 'B>' 'B<'` | the same for the other five coins. Output: `table85_2.txt` | II.6 | 2 min |
| `python3 v2_620.py` | version 2: the estimates of 6.4 (c), (d), the bound (6.20), and the change of the frame in 8.4, in exact 4×4 models | A.8 | 5 s |
| `python3 v2_norm.py` | version 2: the vectors u_2 stated in 8.5 | A.7 | 1 s |

The programs were run again before the publication; the results were the same. "-" in the column of the times means that the program was not run again.

Modules: `coin.py` (coins from Lemma 4.2, M(s;C) with 60 digits), `model4.py`, `testC.py` and `prop63.py` (4×4 models).
