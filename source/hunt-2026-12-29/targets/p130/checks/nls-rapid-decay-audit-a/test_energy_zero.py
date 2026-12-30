# Finding F1: a class of energy 0 can contain several admissible vectors, so the number of
# divisors in a class is not bounded by a power of the energy alone (it is <= |e(c)|+J^2|c_low|+1).
from collections import defaultdict
J, N = 5, 400
best = None
for e1 in range(1, 2*J*J*8):
    high = [(a, b) for a in range(J+1, e1+1) for b in range(a+1, e1+2) if b*b-a*a == e1 and b <= N]
    if len(high) >= 2:
        best = (e1, high); break
print("J_n =", J, ": smallest e_1 with two pairs a<b, a>J_n, b^2-a^2=e_1:", best)
# explicit class: c_low = -6 e_4, q_1 = 0, e_1 = 96, energy -6*16+96 = 0
e1 = 96
high = [(a, b) for a in range(J+1, e1+1) for b in range(a+1, e1+2) if b*b-a*a == e1]
print("c_low = -6 e_4, e_1 = 96, e(c) =", -6*16+e1, ", elements: ", [f"-6e_4+e_{b}-e_{a}" for a, b in high],
      " bound |e(c)|+J^2|c_low|+1 =", 0+J*J*6+1)
