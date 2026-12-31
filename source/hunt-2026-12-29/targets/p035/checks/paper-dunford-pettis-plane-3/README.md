# Programs of audit 3 of the paper (`AUDIT-PAPER-DUNFORD-PETTIS-PLANE-3.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | What it does | Output |
|---|---|---|
| `fd.py` | the scheme for the fast diffusion with period 1, on a mesh that is logarithmic near `y = 0`, and densities with structure on all scales; the programs for the tests 1, 2, 3 and 5 use it | |
| `identities.py` | exact check, with computer algebra, of the identities in Sections 1 to 4 of Appendix V, and (5.1) | `results_identities_1.txt` |
| `identities2.py` | the same for Sections 8 to 10 and 14 to 16; five wrong versions are detected | `results_identities_2.txt` |
| `test_geometry.py`, `test_dev.py` | test 1: Lemmas 1, 2 and 3 for seven densities; the largest value of the quotient of `m - y` and `l` under refinement of the mesh | `results_geometry.txt`, `results_dev.txt` |
| `test_path.py`, `test_path2.py` | test 2: Theorem 7(a), (b) for eight densities, the supremum over all starting points; control without damping | `results_path.txt`, `results_path2.txt` |
| `law.py`, `test_law.py` | test 3: the law of Section 9 for a vector with one label for every scale | `results_law.txt` |
| `moving.py`, `moving2.py` | test 4: (16.2) and (16.3) for the nonlinear law on moving slices | `results_moving.txt`, `results_moving2.txt` |
| `test_labels.py` | test 5: the law for a few of many labels | `results_labels.txt` |
| `test_labels_t.py` | test 6: the same on moving slices, the two quantities in (17.1) | `results_labels_t.txt` |

The numbers of the tests are those in Section 6 of the report.
