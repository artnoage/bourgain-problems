"""Exact check of all Hoelder / Sobolev / interpolation exponents used in the T^4 case (p = 3) of Theorem P, and of the final powers."""
from fractions import Fraction as Fr
F = Fr
ok = True
def chk(name, cond):
    global ok
    ok &= bool(cond)
    print(("OK   " if cond else "FAIL ") + name)

d = 4
def sob(s, r_inv, q_inv):
    "W^{s,r}(T^d) in L^q, subcritical or critical (1<r, q<infinity)"
    return s >= 0 and r_inv - F(s, 1) / d <= q_inv <= r_inv
def holder(total_inv, *invs):
    return sum(invs) == total_inv
def interp(q_inv, a_inv, b_inv, th):
    "L^q between L^a (weight 1-th) and L^b (weight th)"
    return q_inv == (1 - th) * a_inv + th * b_inv and 0 <= th <= 1

# basic embeddings
chk("H^1 in L^4", sob(1, F(1,2), F(1,4)))
chk("Bernstein L^3 -> L^4 costs R^{1/3}", d*(F(1,3)-F(1,4)) == F(1,3))
chk("Strichartz exponent at p=3 has no power loss", F(d,2) - F(d+2,3) == 0)
# correction term of E_2
chk("int (1+|u|)|grad u|^2: 1/4 + 2*3/8 = 1", F(1,4) + 2*F(3,8) == 1)
chk("L^{8/3} = [L^2, L^4]_{1/2}", interp(F(3,8), F(1,2), F(1,4), F(1,2)))
# grad g in L^{3/2}
chk("(1+|u|) grad u: L^4 * L^{12/5} = L^{3/2}", holder(F(2,3), F(1,4), F(5,12)))
chk("L^{12/5} = [L^2, L^3]_{1/2}", interp(F(5,12), F(1,2), F(1,3), F(1,2)))
# grad^2 g in L^{3/2}
chk("(1+|u|) grad^2 u: L^6 * L^2 = L^{3/2}", holder(F(2,3), F(1,6), F(1,2)))
chk("W^{1,12/5} in L^6", sob(1, F(5,12), F(1,6)))
chk("|grad u|^2: L^3 * L^3 = L^{3/2}", holder(F(2,3), F(1,3), F(1,3)))
# third term of (3.1)
chk("(1+|u|)^2|grad u|^2: L^4 L^4 L^4 L^4", 4*F(1,4) == 1)
# powers
inc = 1 + F(2,3)
chk("increment 5/3 < 2", inc < 2)
chk("final power 1/(2-5/3) = 3", 1/(2-inc) == 3)
# H^3 level
chk("L^6 = [L^4, L^12]_{1/2}", interp(F(1,6), F(1,4), F(1,12), F(1,2)))
chk("W^{1,3} in L^12", sob(1, F(1,3), F(1,12)))
chk("H^{4/3} in L^6", sob(F(4,3), F(1,2), F(1,6)))
chk("H^{10/9} in L^{9/2}", sob(F(10,9), F(1,2), F(2,9)))
chk("grad u in H^{4/3}: H^{7/3} between H^2 and H^3 with weight 1/3", F(7,3) == (1-F(1,3))*2 + F(1,3)*3)
chk("grad u in H^{10/9}: H^{19/9} between H^2, H^3 with weight 1/9", F(19,9) == (1-F(1,9))*2 + F(1,9)*3)
chk("|grad^2 u||grad u| in L^{3/2}: L^2 * L^6", holder(F(2,3), F(1,2), F(1,6)))
chk("|grad u|^3 in L^{3/2}: 3 * 2/9", 3*F(2,9) == F(2,3))
chk("|grad^2 u||grad u| in L^2: L^3 * L^6", holder(F(1,2), F(1,3), F(1,6)))
chk("(1+|u|)|grad^2 u| in L^2: L^6 * L^3", holder(F(1,2), F(1,6), F(1,3)))
chk("|u_t||grad^2 u|^2 in L^1: three L^3", 3*F(1,3) == 1)
# k >= 4
chk("L^3 = [L^2, L^4]_{2/3}", interp(F(1,3), F(1,2), F(1,4), F(2,3)))
chk("(k-1,1): L^3 * L^6", holder(F(1,2), F(1,3), F(1,6)))
chk("(2,1,1): L^4 L^8 L^8", holder(F(1,2), F(1,4), F(1,8), F(1,8)))
chk("u_t (grad^{k-1}u)^2: L^4 L^{8/3} L^{8/3}", holder(F(1), F(1,4), F(3,8), F(3,8)))
chk("two factors of order >= k-2 only for k <= 4", all((2*(k-2) <= k) == (k <= 4) for k in range(3, 60)))

# d = 3: gamma = max(3/2, q/2), final power max(2, 2/(6-p)), q = p-2
for p in [F(4), F(9,2), F(5), F(11,2), F(59,10)]:
    q = p - 2
    first = F(3,2) + max(q-3, 0)/2
    g = max(first, q/2, q-2)
    chk(f"d=3, p={p}: gamma=max(3/2,q/2)<2 and 1/(2-gamma)=max(2,2/(6-p))", g == max(F(3,2), q/2) and g < 2 and 1/(2-g) == max(F(2), 2/(6-p)))
print("ALL TRUE" if ok else "SOME FAILED")
