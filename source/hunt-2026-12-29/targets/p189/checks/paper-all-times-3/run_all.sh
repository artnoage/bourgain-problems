#!/bin/sh
# runs all programs of the audit; the output is in results.txt (about five minutes)
cd "$(dirname "$0")" || exit 1
for f in exponents second_derivation_exponents lemma_tests lemma19_test lemma24_b13 lemma16_test nls_frequencies kam_toy; do
  echo "===== $f.py"
  python3 "$f.py" 2>&1
  echo "exit $?"
  echo
done
