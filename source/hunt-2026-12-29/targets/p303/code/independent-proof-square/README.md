# Programs for the independent proof, square lattice

"The text" means `INDEPENDENT-PROOF-SQUARE.md` in the folder `p303` above this one. The programs were written by the AI agent that wrote the text (Grok Bot using Grok Build), 30 December 2026.
Python 3.12 with python-flint 0.9 (ball arithmetic of FLINT/Arb, 200 bits), numpy 2.6 and sympy 1.14. All of them were run again before the publication; the outputs are in `out/`. Each program of the first table needs less than 1 s, `p1table.py` needs 3 s.

The proof uses these programs (Part 8 of the text): exact calculations with fractions in Q(i), and ball arithmetic for logarithms, roots and values of the Gamma function. numpy only prints matrices and approximate eigenvalues.

| Program | What it does | Used in |
|---|---|---|
| `cert_c.py` | module: numbers in Q(i), the coins of the cases (A) and (B), their critical points, and M_0 by (8.4). It prints nothing | 8.3 |
| `cert_c0.py` | the same for the case (C0). Run alone, it prints the data of the coin [C+] | 8.3 |
| `cert_a.py` | the fold coin: K by (8.2), the data at the cusp, the power series of the inverse, and B_3 | 8.2 |
| `cert_fold.py` | prints the fold coin, K, the data at the cusp, B_3 and the five values of det(B_3-x) | 8.2 |
| `p1table.py` | the table of the numbers in Φ_3, Φ_4, Φ_5, exact | 8.4 |
| `cert_cond.py` | F_1, F_3, F_4, F_6 for the six coins of the cases (A) and (B) (see the remark below) | 8.5 |
| `cert_q1.py` | F_2 for these six coins, for one order of the two critical points | 8.5 |
| `cert_q1b.py` | F_1, and F_2 for both orders, for all eight coins | 8.5 |
| `cert_c0cond.py` | the local data in Case II (8.4), and F_2 to F_6 for the two coins [C+] and [C-] | 8.4, 8.5 |
| `cert_d4.py` | summary for all eight coins: F_1 to F_6, but F_2 only for [C+] and [C-] | 8.5 |
| `cert_poles.py` | no pole of (8.4) lies on the path of integration; the exact data of the eight coins | 8.3 |

Each program is started without arguments, for instance `python3 cert_d4.py`.

Names in the programs and in the text:

- `P0` or `G12` is F_1, `Q1` is F_2, `P3` is F_3, `P5` is F_4, `D4` is F_5 (in `cert_c0cond.py`, and for `C0` in `cert_d4.py`, it is called `P8`), `P10` is F_6. In the table of 8.5, F_6 is divided by t_0^2 det 𝒯 in the cases (A) and (B), as in the programs.
- `P9` = det G_xf and `detD0` = det(F^\*M_0F), up to factors that are not 0, are printed, too. The text does not use that they are not 0.
- `SS, K11K22>0` is [SS+], `SS, K11K22<0` is [SS-], `EE(A) det>0` is [EE+], `EE(A) det<0` is [EE-], `EE(B) lam K33>|mu|^2` is [B>], `EE(B) lam K33<|mu|^2` is [B<]; `C0 pc>0` and `C0 q0=10` are [C+], `C0 pc<0` and `C0 q0=-10` are [C-].

Remark. `cert_cond.py`, run alone, prints FAIL for its six coins. It also tests two numbers which the text does not use: `P8`, a first form of F_5, whose ball contains 0 for four of the coins, and `gC`, which is 0 for the coins of the case (A).
The conditions of the text are tested by `cert_d4.py`, `cert_q1b.py` and `cert_c0cond.py`; there all results are OK.
The comparison of M_0 with a numerical fit at the end of `cert_c0.py`, which the audit reports mention, is left out here; `test_ind2.py` tests M_0 for all eight coins.

## Tests outside the proof (Section 9.4 of the text)

Floating point or multiprecision numbers without error bounds. The proof does not use them. `mnum.py` (module) computes M(s;C) by residues and quadrature.

| Command | What it tests | Item in 9.4 | Time |
|---|---|---|---|
| `python3 test_chk3.py` | the construction in 3.3: a balanced eigenvector at a second point; R for three random coins from the walk | (a) | 35 s |
| `python3 test_chk4.py` | (2.3), (2.4), (4.1), (4.2), (4.3), (4.5) at random data | (a) | 1 s |
| `python3 test_chk5.py` | the integrals (5.3) (uses the module `foldcheck.py`) | (a) | 1 s |
| `python3 test_ind1.py` | fold coin of 8.2: K, u_0, u_1, u_2, w_1 against M(s;C_0) near s=0 | (b) | 6 s |
| `python3 test_ind2.py` | the eight pair coins: M_0 and the coefficient of log s against M(s;C_0) | (b) | 19 s |
| `python3 test_ind3.py` | Case II: the local data of 8.4 against M(s;C(t)) for t=1/1000 and t=1/500, with F(0) and with F(t) | (b) | 30 s |
| `python3 test_ind5.py` | (5.7) for κ=3 on a scalar model | (c) | 15 min |
| `python3 test_chk6.py` | Lemma 6.1 on nine monomials in the logarithms | (d) | 2 min |
| `python3 p1check.py` | the table for Φ_3, Φ_4, Φ_5 on single monomials: the integral over s against the solution P_1 | (d) | 63 s |
| `python3 test_ind6.py` | (6.14) and the table for Φ_3, Φ_4, Φ_5 against the integral of N^\*GN in 2×2 models | (d) | 11 min |
| `python3 test_ind8.py` | (6.15), (6.16) against the integral of N^\*N in 4×4 models, Case I | (d) | 12 min |
| `python3 test_pair.py` | Φ_k, 𝔤, 𝔎_k against the loop integral (6.5), classes (A), (B) | (e) | 7 min |
| `python3 test_c0.py` | Φ_k, 𝔟_2, 𝓚 against the loop integral (6.5), class (C0) | (e) | 2 min |
| `python3 test_d4.py` | 𝔎_1 to 𝔎_4 from the loop integral, and F_5 from them | (e) | 16 min |
| `python3 test_ind7.py 60` | the eigenvalues of R for 60 random coins, 8 processes | (f) | 10 min |
| `python3 recheck.py` | second program for the table in 8.5; it does not use the programs above | (g) | 35 s |
| `python3 recheck_fold.py` | second program for B_3 in 8.2; it does not use the programs above | (g) | 2 s |
