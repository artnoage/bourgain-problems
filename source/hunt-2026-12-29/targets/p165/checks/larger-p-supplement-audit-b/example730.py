# the example after (7.30): sup_{|x|<=X_n} theta^{4/(p+3)} log(2+|x|)^{2(p-1)/(p+3)+eps0} / log X_n, X_n = r_{n+1}^{1/2}
# worst case: theta=1 for |x|<=r_n^4, theta=(log|x|)^(-beta) for r_n^4<=|x|<=X_n, log r_{n+1}=(log r_n)^3, log r_1=3
from fractions import Fraction as F
for p,beta in ((7,F(51,100)),(7,F(6,10)),(9,F(105,100)),(21,F(41,10)),(6,F(26,100))):
    gap=F(4*1)*beta/(p+3)-F(2*(p-1),p+3)+1      # 1 - (2(p-1)-4beta)/(p+3)
    eps0=gap/2                                   # admissible choice
    e=float(F(2*(p-1),p+3)+eps0); ed=e-float(4*beta/(p+3))
    out=[]; lr=3.0
    for n in range(1,6):
        lr1=lr**3; lX=lr1/2
        out.append(max((4*lr+0.01)**e, max(lX**ed,(4*lr)**ed))/lX); lr=lr1
    print("p=%d beta=%.2f eps0=%.4f exponent inside=%.3f, decaying part=%.4f :"%(p,beta,eps0,e,ed)," ".join("%.2e"%o for o in out))
