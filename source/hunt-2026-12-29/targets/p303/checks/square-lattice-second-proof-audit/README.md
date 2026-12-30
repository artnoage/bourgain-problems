# Programs and outputs of `AUDIT-SECOND-PROOF.md`

- `code/`: programs of the auditor. The Python programs need numpy, sympy, mpmath and python-flint; `crosscheck.py` imports programs of `../../code/square-lattice-second-proof/`. The C++ programs need GNU extensions and quadruple precision, for example `g++ -O2 -std=gnu++20 code/seg4.cpp -o code/seg4 -lquadmath`.
- `out/` and `run/out_*.txt`: outputs. `run/*.sh`: the scripts of the long runs (in some of them `seg4` is called `seg4f`); the raw logs of these runs are not published.
