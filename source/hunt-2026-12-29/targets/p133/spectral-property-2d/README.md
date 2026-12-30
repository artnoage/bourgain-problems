# The spectral property in dimension 2: how to check the programs

The statement and the proof are in `SPECTRAL-PROPERTY-2D.md` ("the text"). The programs prove the finite lists of inequalities on which the
proof is based. They read no files and need no network.

## What to run

Used here: Python 3.12.3, python-flint 0.9.0 (it contains FLINT 3.6.0), Linux, one core. The second program needs only Python.

    python -m pip install python-flint==0.9.0
    sha256sum -c SHA256SUMS

| command | time | checks | expected output | needed for |
|---|---|---|---|---|
| `python verify_sp2.py` | 17 s | 40 | `out_sp2.txt` | first proof of Theorem 1 |
| `python verify_sp2_second.py` | 8 s | 17 | `out_sp2_second.txt` | second proof of Theorem 1 |
| `python verify_unique.py` | 33 s | 3 | `out_unique.txt` | uniqueness of the ground state; not needed if Kwong's theorem is quoted |

Theorem 1 needs one of the first two programs, not both. `verify_unique.py` imports functions of `verify_sp2.py`; the second program
imports nothing from the other files.

The standard output is always the same, so it can be compared directly, for example `python verify_sp2.py | diff - out_sp2.txt`. The Python
version and the running time are printed on stderr. Another version of python-flint may print slightly different radii.

## What PASS means

Each line `[ok]` is an inequality which the program has proved for the exact real numbers, with all rounding and truncation errors included.
`[x +/- e]` is an interval which contains the exact value. The last line is `PASS: n checks, 0 failed` if all checks hold, and then the exit
status is 0. If a check fails, the line begins with `[FAILED]`, the last line is `FAIL: ...`, and the exit status is 1. If a hypothesis is
violated without which a program cannot go on, it stops with an exception: exit status 1 and no line `PASS`. The checks do not use `assert`,
so `python -O` changes nothing.

PASS says nothing about the lemmas of the text; these have to be read. Section 10 of the text lists the places which deserve the most
careful check, and the functions which have to be trusted.

## Which check belongs to which statement of the text

**`verify_sp2.py`** (Section 6; the statements together are Proposition 7)

| printed check | statement |
|---|---|
| `(Q)` with `beta_-` | Proposition 7 (0): Lemma 1, hypothesis (b) |
| `(Q)` with `beta_+` | Proposition 7 (0): Lemma 1, hypothesis (c) |
| `(Q)` `Q > 0 on [0,24], ...` | Proposition 7 (0): Lemma 1, hypothesis (a), for all initial values between beta_- and beta_+; hypothesis of Lemma 2 |
| `(A)`-`(E)` number of zeros of W in (0,24] | Proposition 7 (1), (2); error bounds by Lemma 8, Section 6.3 |
| `(A)`-`(E)` no zero in [24,oo) | Proposition 7 (1), (2); Lemma 9 |
| `(A)`-`(E)` `lim r W'`, `W(oo)` | Proposition 7 (1), (2); Lemma 9; also needed for the constant c in Section 6.4 |
| `(A)`-`(C)` `(phi,f) < 0` | Proposition 7 (3), i.e. hypothesis (N) of Lemma 6; Lemma 5 and (6.5) |
| all lines after `delta = 0` | not needed for Theorem 1; comparison with published values (Section 9) |

**`verify_sp2_second.py`** (Section 7; the statements together are Proposition 13)

| printed check | statement |
|---|---|
| the first three lines | Lemma 1 (b), (c), (a), and the hypothesis of Lemma 2; error bounds by Lemma 10 |
| `(A')`-`(C')` `y_1 > 0`, `y_2 > 0` | hypotheses of Lemma 4, which give (P) of Lemma 6; Lemma 11(a), Lemma 12(a),(b) |
| `(A')`-`(C')` `(phi,f+e) < 0` | hypothesis (N) of Lemma 6; Lemma 5, Lemma 11(b), Lemma 12(c) |
| `(A')`-`(C')` `int e^2 e^r r dr <= kap/1024` | the condition after (7.1), which makes (4.4) sufficient |
| `(D')`, `(E')` `y > 0` | hypotheses of Lemma 4 on [0,oo) |

**`verify_unique.py`** (Section 8): the checks (a), (b), (c) are the hypotheses (a), (b), (c) of Lemma 14.

## Tests (not part of the proof)

| command | time | content |
|---|---|---|
| `python tests/negative.py` | 2 min | 18 controls: with wrong data the programs must not pass |
| `python tests/check_tables.py` | 1 s | the numbers in the tables of the text occur in the output files |
| `python tests/crosscheck.py` | 5 s | both programs for the same delta: the enclosures of (phi,f) overlap |
| `python tests/compare_deposits.py` | 5 s | comparison with the values printed in the deposit [Per] |

Each test has the exit status 0 only if everything is as expected. The outputs are in `tests/out_*.txt`.
