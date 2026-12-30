# Lemma 4.3: the coefficient bound binom(j+s-1,s) q^s, q = 4|chi|, is the coefficient of z^(j+s) in (z/(1-qz))^j,
# i.e. of the time one flow of z' = q z^2. Exact check with rational numbers.
from fractions import Fraction as Fr
from math import comb, factorial
q=Fr(3,7)
for j in range(1,8):
    # Lie series: (q z^2 d/dz)^s z^j / s!
    c=Fr(1)
    for s in range(0,12):
        assert c/factorial(s)==comb(j+s-1,s)*q**s
        c*=q*(j+s)
    # power series of (z/(1-qz))^j
    ser=[Fr(1)]+[Fr(0)]*11
    for _ in range(j):
        ser=[sum(ser[i]*q**(n-i) for i in range(n+1)) for n in range(12)]
    assert all(ser[s]==comb(j+s-1,s)*q**s for s in range(12))
print('majorant identity: ok')
