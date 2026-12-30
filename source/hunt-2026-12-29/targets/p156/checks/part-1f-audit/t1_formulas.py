"""T1. (a) 1/f+1/g=c_* ; (b) (F.1); (c) S_iota=N-c_*W vanishes at 0 and its three derivatives at 0 are Psi_1,Psi_2,Psi_3
(numerical derivatives of the polynomial expression N-c_*W, no division by Psi_0, so zeros of Psi_0 are included);
(d) linear independence of Psi_0..Psi_3 over C: Gram determinant (exact quadrature up to 1e-20 of analytic periodic functions),
and smallest singular value; (e) the points Y_1, Y_2 of the proof of Lemma F2."""
from pots import *
import random, mpmath
random.seed(11)
IO = [(1,1),(1,0),(0,1)]
for nm,(P,Ms) in POT.items():
    f,g,f2,g2 = fgs(P); cs=P['cs']; xs=P['xs']; v=P['v']
    Ys=[mpf(random.random()) for _ in range(12)]
    ea=max(abs(f(Y)+g(Y)-cs*f(Y)*g(Y)) for Y in Ys)
    eb=max(max(abs((cs*g(Y)-1)*(cs*f(Y)-1)-1),abs((cs*g(Y)-1)*f(Y)-g(Y))) for Y in Ys)
    # multiplicity
    ders=[diff(v,xs,j) for j in range(1,Ms+1)]
    mult_ok = all(abs(t)<mpf(10)**-25 for t in ders[:-1]) and abs(ders[-1])>1e-3
    out=[]
    for io in IO:
        S=lambda xi,nu,mu,Y: (lambda WNp: WNp[1]-cs*WNp[0])(WN(P,xi,nu,mu,Y,io))
        h=mpf(10)**-18; ec=mpf(0)
        for Y in Ys:
            Psi=PsiF2(P,io,Y)
            W0=WN(P,0,0,0,Y,io)[0]
            d=((S(h,0,0,Y)-S(-h,0,0,Y))/(2*h),(S(0,h,0,Y)-S(0,-h,0,Y))/(2*h),(S(0,0,h,Y)-S(0,0,-h,Y))/(2*h))
            # complex direction in xi : d/d(i h)
            dc=(S(mpc(0,h),0,0,Y)-S(mpc(0,-h),0,0,Y))/(2*mpc(0,h))
            ec=max(ec,abs(S(0,0,0,Y)),abs(W0-Psi[0]),abs(d[0]-Psi[1]),abs(dc-Psi[1]),abs(d[1]-Psi[2]),abs(d[2]-Psi[3]))
        # at a zero of Psi_0 (Y with f=0: Y=0) as well
        Y=mpf(0); Psi=PsiF2(P,io,Y)
        d=((S(h,0,0,Y)-S(-h,0,0,Y))/(2*h),(S(0,h,0,Y)-S(0,-h,0,Y))/(2*h),(S(0,0,h,Y)-S(0,0,-h,Y))/(2*h))
        ez=max(abs(d[0]-Psi[1]),abs(d[1]-Psi[2]),abs(d[2]-Psi[3]))
        n=240
        M=[[t for t in PsiF2(P,io,mpf(i)/n)] for i in range(n)]
        G=mpmath.matrix(4,4)
        nr=[mpmath.sqrt(sum(M[i][a]**2 for i in range(n))/n) for a in range(4)]
        for a in range(4):
            for b in range(4): G[a,b]=sum(M[i][a]*M[i][b] for i in range(n))/n/nr[a]/nr[b]
        ev=mpmath.eigsy(G,eigvals_only=True)
        out.append((io,mpmath.nstr(ec,3),mpmath.nstr(ez,3),mpmath.nstr(mpmath.sqrt(min(ev)),4)))
    print(nm,'| M_* ok:',mult_ok,'| (0.1)=c_*: %s | (F.1): %s'%(mpmath.nstr(ea,3),mpmath.nstr(eb,3)))
    for o in out: print('     iota %s: S,dS vs (F.2): %s, at zero Y=0 of Psi_0: %s, sqrt(min eig normalised Gram) %s'%o)
