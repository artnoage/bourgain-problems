"""Quick exact checks of the places where Proposition 34.1 is used (Sections 35-37)."""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 30
def q(t):
    d = {}
    for a in (0,4,7,11): d[t+a] = d.get(t+a,0)+1
    for b in (1,2,9,10): d[t+b] = d.get(t+b,0)-1
    return d
for t in range(0,60):
    Q=q(t)
    assert all(sum(n**r*c for n,c in Q.items())==0 for r in range(4))
    assert sum(n**4*c for n,c in Q.items())==720 and sum(n**5*c for n,c in Q.items())==3600*t+19800
D=lambda j:{n:2*c for n,c in q(24*j+1).items()}
Y=lambda j:{n:2*c for n,c in q(24*j+13).items()}
s=lambda j:24*j+6
seen=set()
for j in range(20):
    for S in (D(j),Y(j)):
        assert sum(c*c for c in S.values())==32 and sum(S.values())==0
        assert not (set(S)&seen); seen|=set(S)
assert not (seen & {s(j) for j in range(20)})
print("supports D_0:",sorted(D(0))," Y_0:",sorted(Y(0)))
def comb(*terms):
    out={}
    for c,v in terms:
        for n,x in v.items(): out[n]=out.get(n,0)+c*x
    return {n:x for n,x in out.items() if x}
def mom(v): return [sum(n**r*x for n,x in v.items()) for r in range(4)]
for j in range(6):
    vs=[comb((1,D(j)),(-2,D(j+1))),Y(j+1),comb((1,Y(j+1)),(-1,Y(j))),comb((1,Y(j+1)),(1,Y(j)),(-1,D(j))),comb((2,Y(j+1)),(-1,D(j))),comb((1,D(j)),(-2,Y(j)))]
    assert all(mom(v)==[0,0,0,0] for v in vs)
    # moduli of the four monomials of R_j: exponent of I_n
    def mod(pref,k):
        out={n:F(abs(x),2) for n,x in k.items()}
        for v,mult in pref:
            for n in v: out[n]=out.get(n,0)+mult
        return out
    M=[mod([(D(j),1),(Y(j),1),(Y(j+1),1)],vs[2]),mod([(Y(j),1),(Y(j+1),1)],vs[3]),mod([(Y(j),2)],vs[4]),mod([(Y(j+1),2)],vs[5])]
    target={**{n:F(1) for n in D(j)},**{n:F(2) for n in Y(j)},**{n:F(2) for n in Y(j+1)}}
    assert all(x==target for x in M)
    deg=[sum(mod([],vs[0]).values()), 1+sum(mod([],vs[1]).values()), sum(M[0].values())]
    assert deg==[24,9,40]
# phases of the 3rd/4th monomial: A+B = 2y_{j+1}-d_j, A-B = d_j-2y_j : clear
# J_2 constant, exponents
c=mp.mpf(439200+219600)/mp.sqrt(mp.mpf(11)/6)-mp.mpf(439200)/mp.sqrt(mp.mpf(4)/3)
print("J_2 constant",c, "; sum 2^-j(172800 j+46800) =",172800*2+46800*2,"; y part =",F(133200,2)+F(172800+133200,2))
print("NLS constant",1440*(mp.mpf(3)/mp.sqrt(mp.mpf(11)/6)-2/mp.sqrt(mp.mpf(4)/3)))
for p in range(2,8):
    k=4*p+11; r=2*p+3
    assert 2*r+5==k and 30+199*k+200*r==1196*p+2819
print("exponents of T ok; w/u exponent (kappa rho)^16 -> r_e=(kappa rho)^4:", (38-22,40-24))
