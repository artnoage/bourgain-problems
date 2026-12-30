# Exact test of the optional example and of (c),(d) of Finding F1 (evidence only).
# f_i = r_i^k psi((x-z_i)/r_i), z_i = 2^-i, r_i = z_i/10, psi = 1 near 0, supp psi in B(0,2).  (d = 1)
# J_0 f_i = 0 and J_{z_i} f_i = r_i^k (constant), so w_{f_i}(0,z_i,0) = -(r_i/z_i)^k = -10^-k.
from fractions import Fraction as Fr
for k in range(1,5):
    vals=set()
    ok=True
    for i in range(1,40):
        z=Fr(1,2**i); r=z/10
        vals.add((0-r**k)/z**k)
        zn=z/2; rn=zn/10
        ok &= (z-2*r > zn+2*rn)
    print(k, vals, "supports disjoint:", ok)
