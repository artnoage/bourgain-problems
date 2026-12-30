#!/bin/bash
# reruns every check of the audit and writes one log per script
cd "$(dirname "$0")"; mkdir -p logs
[ -f libquad.so ] || g++ -O3 -march=native -shared -fPIC -o libquad.so quad.cpp
export OPENBLAS_NUM_THREADS=2
for s in sym_relations second_derivation report_formulas lemma1 T1norm lemma2_num lemma3_num ipr step2_prob step2_const extra prop2_num adversary adversary_smallW lemma4_num big; do
  if [ -f $s.py ]; then SECONDS=0; python3 $s.py > logs/$s.log 2>&1; echo "$s exit $? ${SECONDS}s" >> logs/status.txt; fi
done
echo ALLDONE >> logs/status.txt
