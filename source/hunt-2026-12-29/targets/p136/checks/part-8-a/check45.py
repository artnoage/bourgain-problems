# Exact numbers in 45.1-45.5 (auditor's own code)
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40

def data(p):
    nu = p-2; B = 4**(p+1); L = 2*B+1
    n = lambda i: 2**nu*(2*i+1)
    ND = lambda j: sum(n(j*L+a)**2 for a in range(B))
    NY = lambda j: sum(n(j*L+B+a)**2 for a in range(B))
    Q = 4**nu*L*L*B
    return nu, B, L, n, ND, NY, Q

# closed forms for the sums, to be able to sum all j
def ND_poly(p):
    nu, B, L, n, ND, NY, Q = data(p)
    # sum_a (2(jL+a)+1)^2 = 4L^2B j^2 + 4L j sum(2a+1) + sum (2a+1)^2 , sum(2a+1)=B^2
    s2 = sum((2*a+1)**2 for a in range(B))
    f = lambda j: 4**nu*(4*L*L*B*j*j+4*L*j*B*B+s2)
    assert all(f(j) == ND(j) for j in range(4))
    # sum_j 4^-j f(j): sum=4/3, j: 4/9, j^2: 20/27
    tot = 4**nu*(4*L*L*B*Fr(20, 27)+4*L*B*B*Fr(4, 9)+s2*Fr(4, 3))
    return tot

S0 = sum(Fr(1, 4**j)*(2*j+1)**2 for j in range(200))
print("sum 4^-j (2j+1)^2 - 164/27 =", float(S0-Fr(164, 27)))
for p in range(2, 8):
    nu, B, L, n, ND, NY, Q = data(p)
    tot = ND_poly(p)
    Y = NY(0)+NY(1)
    br = Fr(6, 44)*Y-Fr(9, 44)*tot
    assert Y >= 14*Q and tot <= Fr(164, 27)*Q and br >= Fr(2, 3)*Q
    print("p=%d Q=%d  (N(Y0)+N(Y1))/Q=%.4f  sum4^-jN(Dj)/Q=%.4f  bracket/Q=%.4f (text: >= 2/3)  3B/L=%.5f  160 pi^2*2/3=%.1f"
          % (p, Q, Y/Q, float(tot/Q), float(br/Q), 3*B/L, float(160*mp.pi**2*2/3)))

# theta_j at x=0 and x=1/2, norms of v_0 and v_N, bounds
def theta(x, J):
    t = [Fr(x)]
    for j in range(J): t.append(min(t[-1], Fr(1, 2**j)-t[-1]))
    return t
print("theta(1/2) =", [str(t) for t in theta(Fr(1, 2), 6)], " theta(0) =", [str(t) for t in theta(0, 4)])
m = 60
v0 = sum(Fr(1, 4**j) for j in range(m+1)); vN = v0+Fr(1, 2)
print("|v_0|^2 ->", float(v0), "4/3;  |v_N|^2 ->", float(vN), "11/6")
print("mu_0 =", mp.sqrt(mp.mpf(3)/4), " mu_N =", mp.sqrt(mp.mpf(6)/11), " so I_n (n in N_p) changes by (mu_N + O(sqrt kappa)) kappa = 0.7385.. kappa; text: >= 0.62 kappa")
# guaranteed bound with the constants of 34.2 only
print("guaranteed: 2*(0.70/2-0.02-0.02) =", 2*(0.35-0.04))
# exponents
for p in (2, 3, 4):
    B = 4**(p+1); M = 2*p+3
    # T <= C eps^-1 l^30 Lambda^4 / (w/eps), Lambda ~ rho^-5B, w ~ rho^5B, rho = l^-M
    assert 30+4*5*B*M+5*B*M+1 == 25*(2*p+3)*4**(p+1)+31
print("exponent C(p) = 30 + 20BM + 5BM + 1 ok; 1/(2 log 2) =", 1/(2*mp.log(2)))
# 45.6: 0.99/8 >= 0.12 ; q <= 0.12*(2*1.01)^2
print("0.99/8 =", 0.99/8, " max q =", 0.12*(2*mp.sqrt(1.02))**2, " |Z|+q/2 <=", mp.sqrt(1.02)+0.25)
