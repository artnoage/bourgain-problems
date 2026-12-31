#!/bin/bash
# illustration: exchange in the resonant quadruple (3,11;7,9) in the presence of the low mode 1, full equation (24 modes, no truncation effect)
{
for A in 0.05 0.025; do for r in 0.1 0.03 0.01 0.003; do for s in 1 2 3 4; do echo "24 $A 1 2 $r 920 0.004 $s 1"; done; done; done
} | xargs -P 8 -L 1 ./strang_quad > strang_tmp.out
sort strang_tmp.out > strang_quad.out; rm strang_tmp.out
echo done >> strang_quad.out
