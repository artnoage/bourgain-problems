"""Predicted squares of the T_+ and T_- components of the class that becomes algebraic when (M1), (M2) or (M3) fails (exact).
alpha = alpha_Pi + alpha_+ + alpha_-;  alpha +- sigma alpha;  sigma Theta_f = -Theta_{-f}, sigma l' = l'."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from lattice import *
def comp(E,k,astar):
    """E = products with Theta_f, k = alpha.l', astar = alpha.alpha^* ; returns squares of alpha_+, alpha_-"""
    dp=[E[i]-E[opp[i]] for i in range(12)]; dm=[E[i]+E[opp[i]] for i in range(12)]
    # (alpha+sigma alpha)^2 = -4-2 astar = dp^2 - 2k^2 + 4 alpha_+^2 ; (alpha-sigma alpha)^2 = -4+2 astar = dm^2 + 4 alpha_-^2
    return (F(-4-2*astar)-F(str(sq(dp)))+2*F(k)**2)/4,(F(-4+2*astar)-F(str(sq(dm))))/4
def cyc_at(I):
    fs=[i for i in range(12) if I in face[i]]; c=[fs[0]]
    while len(c)<4: c.append(next(j for j in fs if j not in c and G[c[-1],j]==1))
    return c
if __name__=="__main__":
    for I in four:
        E=[0]*12
        for k,i in enumerate(cyc_at(I)): E[i]=(-1)**k
        print("(M1) node at p_I, I =",I," alpha_+^2, alpha_-^2 =",*comp(E,0,0))
    out=set()
    for f in range(12):
        nb=[j for j in range(12) if G[f,j]==1]
        for g,h in combinations(nb,2):
            if set(face[f])&set(face[g])&set(face[h]): continue
            E=[0]*12; E[f]=-1; E[g]=E[h]=1
            for k in (F(1,2),F(3,2)): out.add((k,)+comp(E,k,0))
    print("(M2) line E: (|k|, E_+^2, E_-^2):",sorted(out))
    Z=[0]*12; print("(M3) non-real node, k=0: ",*comp(Z,0,0)," W_D: k=1, alpha^*=-alpha (astar=2):",*comp(Z,1,2))
    print("non-real critical pair on the circle (component E of I_2 with E.E^*: E^*=E, astar=-2): k'=0:",*comp(Z,0,-2))
