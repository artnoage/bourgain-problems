"""Finding 2: the sentence of [R] after (5.4), "conflicts at the scale R are possible only at places where the strands with the property in
Lemma 6 are all parallel up to an angle 1/10", is false as written.  R = 1; five labels of J have the function f, all other functions are 0.
Everything is checked with exact rational numbers (squares of distances)."""
from fractions import Fraction as F
d2 = lambda a, b: (a[0]-b[0])**2+(a[1]-b[1])**2
o = (F(0), F(0))

# Example (i): f(y) = min(1/10, max(0, 1/5-|y-x'|)); long straight strands on the two axes (positions x_1 = x_2 = 0);
# straight strands of length <= 1/20 through x and x'.
xp = (F(1, 3), F(1, 3)); x = (F(-1, 6), F(-1, 6))
assert d2(x, xp) == F(1, 2) and F(1, 4) <= d2(x, xp) <= 1      # R/2 <= |x-x'| = 1/sqrt 2 <= R
assert max(d2(x, o), d2(xp, o)) <= 1                           # all positions have mutual distances <= R
assert min(xp[0], xp[1]) > F(1, 5)                             # distance of x' from both axes > 1/5: f = 0 on both long strands
assert d2(x, xp) > (F(1, 5)+F(1, 20))**2                       # f = 0 on the disc of radius 1/20 about x: on the short strand of x
assert F(1, 5)-F(1, 20) >= F(1, 10)                            # f = 1/10 on the disc of radius 1/20 about x': on the short strand of x'
change_i = F(1, 10)
# f is 1-Lipschitz (minimum and maximum of constants and of a function 1/5-|y-x'|)

# Example (ii): f(y) = y_2; long horizontal strands through x = (0,0) and x' = (0,7/10); a long vertical strand through (0,0).
x2, xp2 = o, (F(0), F(7, 10))
assert F(1, 4) <= d2(x2, xp2) <= 1
change_ii = xp2[1]-x2[1]                                       # f is constant on horizontal lines, and has the slope 1 on the vertical strand

for e in (F(1, 8), F(1, 100)):                                 # eps' ; C_1 = 400/eps'; every kappa < 1/(80 C_1) is admitted
    C1 = 400/e; kappa = 1/(81*C1)
    assert 8*C1*kappa < min(change_i, change_ii) and kappa < 1
print("RESULT (i): |x-x'|^2 = 1/2, five labels change by 1/10 > 8 C_1 kappa R, J is flat along all four strands, the two long strands are orthogonal")
print("RESULT (ii): |x-x'| = 7/10, five labels change by 7/10, long horizontal strands (J flat) and a long vertical strand (J not flat)")
