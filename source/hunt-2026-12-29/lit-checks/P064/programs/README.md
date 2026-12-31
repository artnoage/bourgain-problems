# Programs of the three readers

The programs test identities, counts and lemmas of the papers that are discussed in [P064.md](../../P064.md). They are evidence, not proof. They were
written by AI agents. Needed: Python 3 with numpy, scipy and sympy, and for two programs of B also g++ with OpenMP.

Run a program inside its own folder, for example `cd A; python3 test_section2.py`. It prints to the screen.

| Folder | Program | Arguments | Stored output |
|---|---|---|---|
| A | `heisenberg_squares.py` | `512,1024,2048` | `heisenberg_squares.txt` |
| A | the six other programs | none | same name with the ending `.txt` |
| B | `run_all.sh` runs all programs of B | none | folder `out` |
| C | `test_small_facts.py` | none | `small_facts.txt` |
| C | `test_second_paper.py` | none | `second_paper.txt` |
| C | `test_theorem12_squares.py` | none | `theorem12.txt` |
| C | `test_major_arcs.py` | `5 11` | `major_arcs.txt` |
| C | `test_primes_cube_lemma.py` | none | `primes_cube.txt`, parts E1 and E2 |
| C | `primes_period.py` | none | `primes_cube.txt`, part E3 |

`C/major_arcs_first_run_coarse_table.txt` comes from an earlier version of `test_major_arcs.py`, with a table that was too coarse. That version was
not kept. `C/primes_period.py` was written for this publication, because the first calculation of part E3 was not kept. It prints the same lines.

On 31 December 2026 all Python programs were run again from these folders. They gave the stored outputs, apart from the running times. The two C++
programs of B were compiled again and run for their first line only, with the stored result.
