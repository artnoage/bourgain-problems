# Exact check of the tables and of the numerical inequalities of 8.6, 8.7.  Auditor B.
# The tables tt and ts are those of the first version of the text. The three entries with ok=False are repaired in the final version (finding 1).
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import pickle, math
As, f, T, y, Y = pickle.load(open('exact60.pkl','rb'))
txt_y = {1:Fr(2,3),2:Fr(2,9),3:Fr(22,81),4:Fr(38,243),5:Fr(134,729),6:Fr(818,6561),7:Fr(2818,19683),8:Fr(6226,59049)}
txt_Y = {1:Fr(4,3),2:Fr(8,9),3:Fr(68,81),4:Fr(176,243),5:Fr(508,729),6:Fr(4184,6561),7:Fr(12188,19683),8:Fr(34336,59049)}
print("table y_n:", all(txt_y[n]==y[n] for n in txt_y), "  table Y_n:", all(txt_Y[n]==Y[n] for n in txt_Y))
# decay constants: y_n <= c n^{-2/3} <=> y_n^3 n^2 <= c^3 ; Y_n <= c n^{-1/3} <=> Y_n^3 n <= c^3
for n in (7,8):
    print(n, "y:", y[n]**3*n**2 <= Fr(524,1000)**3, " Y:", Y[n]**3*n <= Fr(1185,1000)**3,
          float(y[n])*n**(2/3), float(Y[n])*n**(1/3))
print("(8.15): 0.524*1.185/2 =", Fr(524*1185,2*10**6), float(Fr(524*1185,2*10**6)), "<= 0.3105", Fr(524*1185,2*10**6) <= Fr(3105,10000),
      "; 0.524^2 =", float(Fr(524,1000)**2), "<= 0.2746", Fr(524,1000)**2 <= Fr(2746,10000))
# direct check of (8.15) for 7<=n<=60
print("(8.15) for 7<=n<=60:", all(abs(f[n])*n <= Fr(3105,10000) for n in range(7,61)), all(T[n]**3*n**4 <= Fr(2746,10000)**3 for n in range(7,61)))
t = {n:(f[n]+Fr(4,9)*f[n-1])**2 for n in range(2,61)}
s = {n:Fr(1,2)*(Fr(2,3)*f[n]+T[n]+Fr(4,27)*T[n-1])**2+(Fr(1,3)*f[n]+Fr(2,27)*T[n-1])**2 for n in range(2,61)}
tt = {2:'.009755',3:'.004916',4:'.000036',5:'.001512',6:'.000128',7:'.000711',8:'.000120'}
ts = {2:'.020729',3:'.001193',4:'.003268',5:'.000397',6:'.001355',7:'.000208',8:'.000737'}
def ceil6(x): return Fr(-((-x.numerator*10**6)//x.denominator),10**6)
for n in range(2,9):
    print(n, "t_n = %.9f table %s ok=%s roundup=%s" % (float(t[n]), tt[n], t[n] <= Fr(tt[n]), ceil6(t[n])==Fr(tt[n])),
             "s_n = %.9f table %s ok=%s roundup=%s" % (float(s[n]), ts[n], s[n] <= Fr(ts[n]), ceil6(s[n])==Fr(ts[n])))
sumt, sums = sum(Fr(v) for v in tt.values()), sum(Fr(v) for v in ts.values())
print("sums of the table:", float(sumt), sumt < Fr(172,10000), float(sums), sums < Fr(279,10000))
# direct matrix check of t_n, s_n against H_n = M_n - M_{n-1} M_1 for n<=60
def Mn(n):
    if n == 0: return [[Fr(int(i==j)) for j in range(3)] for i in range(3)]
    F, g = f[n], T[n]
    return [[2*F/3, F/3+g/2, F/3+g/2],[F/3-g/2, 2*F/3, -F/3],[F/3-g/2, -F/3, 2*F/3]]
mul = lambda X, Z: [[sum(X[i][k]*Z[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
good = True
for n in range(2,61):
    Q = mul(Mn(n-1), Mn(1)); H = [[Mn(n)[i][j]-Q[i][j] for j in range(3)] for i in range(3)]
    na = sum((H[i][1]-H[i][2])**2 for i in range(3))/2; ns = sum((H[i][1]+H[i][2])**2 for i in range(3))/2
    good &= (na == t[n]) and (ns == s[n])
print("t_n = |H_n psi_a|^2, s_n = |H_n psi_s|^2 for n=2..60:", good)
M1 = Mn(1)
print("|M1 e0|^2, |M1 psi_a|^2, |M1 psi_s|^2 *729 =", 729*sum(M1[i][0]**2 for i in range(3)), 729*sum((M1[i][1]-M1[i][2])**2 for i in range(3))/2, 729*sum((M1[i][1]+M1[i][2])**2 for i in range(3))/2)
# tail n>=9
print("9 > 2.08^3:", 9 > Fr(208,100)**3, " 0.2746/2.08 <= .1321:", Fr(2746,10000)/Fr(208,100) <= Fr(1321,10000),
      " 0.1373*9/8 <= .1545:", Fr(2746,20000)*Fr(9,8) <= Fr(1545,10000))
print("2/3*.3105=.2070:", Fr(2,3)*Fr(3105,10000)==Fr(207,1000), " 4/27*.1545<=.0229:", Fr(4,27)*Fr(1545,10000)<=Fr(229,10000),
      " .1035:", Fr(1,3)*Fr(3105,10000)==Fr(1035,10000), " 2/27*.1545<=.0115:", Fr(2,27)*Fr(1545,10000)<=Fr(115,10000))
b = Fr(1,2)*(Fr(2070+1321+229,10000))**2+Fr(1035+115,10000)**2
print("s_n n^2 bound:", float(b), b <= Fr(788,10000), "  t_n n^2 bound", float(Fr(3105,10000)**2), " /8 =", float(Fr(3105,10000)**2/8), Fr(3105,10000)**2/8 <= Fr(121,10000), "  .0788/8<=.0099", Fr(788,10000)/8 <= Fr(99,10000))
print("bounds hold for 9<=n<=60:", all(t[n]*n*n <= Fr(3105,10000)**2 for n in range(9,61)), all(s[n]*n*n <= Fr(788,10000) for n in range(9,61)))
print("sum t:", Fr(172,10000)+Fr(121,10000) == Fr(293,10000), " sum s:", Fr(279,10000)+Fr(99,10000) == Fr(378,10000))
print("final: 24/729+4*.0378 =", float(Fr(24,729)+4*Fr(378,10000)), "<.185", Fr(24,729)+4*Fr(378,10000) < Fr(185,1000), "; 144/729 =", float(Fr(144,729)), ">.197", Fr(144,729) > Fr(197,1000),
      "; 144/729+4*.0293 =", float(Fr(144,729)+4*Fr(293,10000)), "<.315", Fr(144,729)+4*Fr(293,10000) < Fr(315,1000), "; 264/729 =", float(Fr(264,729)), ">.362", Fr(264,729) > Fr(362,1000))
print("true partial sums (n<=60): sum t", float(sum(t.values())), " sum s", float(sum(s.values())))
for name, vec in (("e0",(1,0,0)),("psi_a",(0,1,-1)),("psi_s",(0,1,1))):
    nn = sum(v*v for v in vec)
    print("p(%s) >= %.6f (n<=60)" % (name, float(sum(sum(sum(As[m][i][j]*vec[j] for j in range(3))**2 for i in range(3)) for m in range(1,61))/nn)))
