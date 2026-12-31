# Programs of the second audit of the paper (`AUDIT-PAPER-ALL-TIMES-2.md`)

The auditor, an AI agent, wrote these programs to test single steps of the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf`. They are evidence, not proof, and the paper does not use them.

| Program | Output | What it tests | In the report |
|---|---|---|---|
| `exponents.py` | `exponents.txt` | all exponents of Sections 4 to 8 with their margins, for d = 1, …, 4, in rational arithmetic | Section 5 |
| `rho0_and_M0_figures.py` | `rho0_and_M0_figures.txt` | the bounds for M_0 and ρ_0, for d = 1, 2, 3 | Section 2, finding 1 |
| `bookkeeping.py` | `bookkeeping.txt` | the numbers C' and ℓ of Sections 5 to 8 for d = 1: they are finite, and they stay bounded for β → 0 | Section 4 (a) |
| `second_derivation_exponents.py` | `second_derivation_exponents.txt` | the exponents of the two second derivations | Section 6 |
| `first_normal_form.py` | `first_normal_form.txt` | the first normal form for two and three sites with about 40 digits: (4.10), (5.6), (5.9), (6.3), (6.6), (6.7) | Section 7 |
| `second_normal_form.py` | `second_normal_form.txt` | Lemma 13 and (8.2) for K_2 = 1, 2, 3 | Section 7 |
| `frequencies.py`, `split.c` | `frequencies.txt` | the true frequencies of two and three coupled sites, and their derivatives with respect to the parameters v and to the actions | Sections 4 (e) and 7 |
| `end_to_end.py` | `end_to_end.txt` | these frequencies compared with ω^B and with the next order | Section 7 |
| `lemma10_mc.py` | `lemma10_mc.txt` | Lemma 10 for two and three sites, with random samples | Section 7 |
| `appendix_D_checks.py` | `appendix_D_checks.txt` | Lemmas 27, 28 and 31, and the exponents of Section 11 and Appendix D | Section 10 |
| `compare_formulas.py` | `compare_formulas_audited.txt`, `compare_formulas_published.txt` | which formulas of Sections 4 to 8 occur only in the paper, or only in the note `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` (in the folder `targets/p130`) | Section 8 |
| `pdf_links.py` | `pdf_links_audited.txt`, `pdf_links_published.txt` | whether the links on the numbers of formulas in the PDF lead to the right formula | Section 2, finding 2 |

```
for f in exponents rho0_and_M0_figures bookkeeping second_derivation_exponents first_normal_form second_normal_form lemma10_mc appendix_D_checks; do python3 $f.py; done
gcc -O3 -shared -fPIC -o libsplit.so split.c -lm
python3 frequencies.py; python3 end_to_end.py
python3 compare_formulas.py paper.tex NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md
python3 pdf_links.py paper.pdf
```

`end_to_end.py` imports `first_normal_form.py` and `frequencies.py`. The programs use NumPy, SymPy, mpmath and PyMuPDF. In `compare_formulas.py` the names of the two texts were fixed; now they are arguments. Apart from this, only the name of the report was changed in one comment.

The outputs with "audited" in the name belong to the version of the paper which was audited, those with "published" to the version in `papers/`. In the audited version eight links lead to the wrong formula, in the published one none. The lists of `compare_formulas.py` contain differences in the layout (for example several formulas in one display) and, for the published version, the formulas of the corrections.

All programs were run again on 31 December 2026, before the publication (Python 3.12.3, NumPy 2.6.0, SymPy 1.14.0, mpmath 1.3.0, PyMuPDF 2.3, gcc 13.3.0). The text files are the outputs of these runs. They are the same as those of the auditor, except for the running times and the names of files; the two files with "published" in the name are new. Running times: `lemma10_mc.py` 13 minutes (with other programs at the same time), `second_normal_form.py` 2 minutes, `frequencies.py` and `pdf_links.py` about 45 seconds, each of the others less than 20 seconds.
