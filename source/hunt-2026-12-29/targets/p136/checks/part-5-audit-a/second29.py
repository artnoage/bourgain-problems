# (1) second derivation of Lemma 29.2: on ANY finite set A of modes (inner index restricted to A, so that h_1 may contain non-trivial resonances)
#     the resonant part of {E_4,H_4} equals {W,h_1}, h_1=[1/2{H4,chi2}]_res; and E_6 (non-resonant part) = -1/2{E_4,chi2} - {W,chi_3} without resonant part.
# (2) Proposition 26.1(ii) and (i) with own code: coefficient 3 lambda^2; formula for the octet, for random rational G.
from poly import *
import random, sys
from nf281 import rG, split
random.seed(3)
def chi_of(P,G): return {k:cmul(c,(Fr(0),1/Fr(Om(G,k)))) for k,c in split(P,G)[1].items()}
def part1(A,G,lam):
    H=H4(A,lam); w={a:Fr(random.randint(0,40),3) for a in A}
    W={((a,),(a,)):(w[a],Fr(0)) for a in A if w[a]}
    c2=chi_of(H,G)
    E4={k:(c[0]*(sum(w[a] for a in k[0])-sum(w[a] for a in k[1]))/Om(G,k),Fr(0)) for k,c in H.items() if Om(G,k)!=0}
    E4={k:c for k,c in E4.items() if c[0]!=0}
    assert E4==scale(bracket(W,c2),-1)
    half=scale(bracket(H,c2),Fr(1,2)); h0=split(H,G)[0]
    G3=add(half,scale(bracket(h0,c2),Fr(1,2)))
    h1=split(G3,G)[0]; assert h1==split(half,G)[0]
    c3=chi_of(G3,G)
    B=bracket(E4,H); res,non=split(B,G)
    r2=bracket(W,h1); assert res==r2
    E6={k:cmul(c,(Fr(0),-1/Fr(Om(G,k)))) for k,c in non.items()}     # {E6,Lambda} = -non : (-i Om) e6 = -c -> e6 = c/(i Om)
    E6nf=add(scale(bracket(E4,c2),Fr(-1,2)),scale(bracket(W,c3),-1))
    assert split(E6nf,G)[1]==E6
    return len(res),len(non)
six=[(3,1),(-1,2),(-2,-3),(2,-1),(1,3),(-3,-2)]
if __name__=='__main__':
    for A in (six,six+[(0,0)],six+[(0,4),(5,0)],[(x,) for x in (-3,-2,0,1,2,4,5)],[(0,0),(1,0),(0,1),(1,1),(2,1),(1,2),(2,0)]):
        G=rG(len(A[0])); print('modes',len(A),'resonant part of {E4,H4} = {W,h1}: number of its monomials',part1(A,G,Fr(3,2))[0],'; E_6 = non-resonant part of -1/2{E4,chi2}-{W,chi3}: exact'); sys.stdout.flush()
    # (2)
    from mpmath import mp, mpf, sqrt
    mp.dps=40
    def coeff6(n0,m0,G,lam):
        d=len(n0[0]); tot=0
        for n in set(itertools.permutations(n0)):
            for m in set(itertools.permutations(m0)):
                l=tuple(n[0][i]+n[1][i]-m[0][i] for i in range(d))
                for V,s in ((((n[0],n[1]),(m[0],l)),1),(((l,n[2]),(m[1],m[2])),-1)):
                    if sorted(V[0])!=sorted(V[1]): tot+=s/Om(G,V)
        return lam**2*tot/2
    G=[[mpf(1),sqrt(2)],[sqrt(2),mpf(3)]]
    print('26.1(ii): coefficient / lambda^2 =',coeff6([(0,-1),(0,0),(0,1)],[(-2,0),(1,0),(1,0)],G,mpf(1)))
    def octet(G,n,m):
        fac=list(n); fam=list(m); d=2
        inner=set()
        for a,b in itertools.combinations(range(4),2):
            for c in range(4):
                inner.add(tuple(n[a][i]+n[b][i]-m[c][i] for i in range(d))); inner.add(tuple(m[a][i]+m[b][i]-n[c][i] for i in range(d)))
        A=sorted(set(n)|set(m)|inner)
        H=H4(A,1); c2=chi_of(H,G); h0=split(H,G)[0]
        target=(tuple(sorted(n)),tuple(sorted(m)))
        def coef_in_bracket(S,K):       # coefficient of target in {S,K}, K quartic: loop over monomials of K which have three factors in the target
            tot=(Fr(0),Fr(0)); tn,tm=Counter(target[0]),Counter(target[1])
            for (kn,km),y in K.items():
                for side in (0,1):
                    for l in set(kn if side==0 else km):
                        rn,rm=list(kn),list(km)
                        mult=(kn if side==0 else km).count(l)
                        (rn if side==0 else rm).remove(l)
                        cn,cm=Counter(rn),Counter(rm)
                        if any(cn[a]>tn[a] for a in cn) or any(cm[a]>tm[a] for a in cm): continue
                        sn=list((tn-cn).elements()); sm=list((tm-cm).elements())
                        (sm if side==0 else sn).append(l)
                        k=(tuple(sorted(sn)),tuple(sorted(sm))); x=S.get(k)
                        if x is None: continue
                        ms=(k[1] if side==0 else k[0]).count(l)
                        # side 0: derivative of S in bar v_l, of K in v_l: +i ; side 1: d_{v_l}S d_{bar v_l}K : -i
                        z=cmul(cmul(x,y),(Fr(0),Fr(1) if side==0 else Fr(-1))); tot=(tot[0]+mult*ms*z[0],tot[1]+mult*ms*z[1])
            return tot
        a=coef_in_bracket(bracket(H,c2),c2); b=coef_in_bracket(bracket(h0,c2),c2)
        assert a[1]==0 and b[1]==0
        return a[0]/3+b[0]/6
    n=[(0,0),(0,2),(1,1),(1,1)]; m=[(0,1),(0,1),(1,0),(1,2)]
    for _ in range(4):
        G=rG(2); a,b,c=G[0][0],G[0][1],G[1][1]
        f=8*(a*c-b*b)**2*(a*c+b*b)/(a*b*b*c*(a*a-4*b*b)*(b*b-4*c*c)); r=octet(G,n,m)
        print('26.1(i): coefficient from iterated brackets equals the formula:',r==f,float(f)); sys.stdout.flush()
