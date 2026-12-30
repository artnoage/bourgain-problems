# Lemma 5 by residues (independent of the quadrature in check_lemma5.py): int psi_E(a)^2/R_E(b)^2 dE = pi, exact integer polynomials, 40 digits
import random, mpmath as mp
random.seed(12345); mp.mp.dps=40
def polys(V):
    p=[[0],[1]]
    for n in range(1,len(V)+1):
        q=[0]*(len(p[n])+1)
        for i,c in enumerate(p[n]): q[i+1]+=c; q[i]-=V[n-1]*c
        for i,c in enumerate(p[n-1]): q[i]-=c
        p.append(q)
    return p
ev=lambda c,z: mp.polyval([mp.mpf(x) for x in reversed(c)],z)
for trial in range(4):
    b=random.choice([4,6,7]); V=[random.choice([-2,-1,0,0,1,3]) for _ in range(b)]
    P=polys(V)
    g=[mp.mpc(P[b+1][i], P[b][i] if i<len(P[b]) else 0) for i in range(b+1)]
    roots=mp.polyroots(list(reversed(g)),maxsteps=500,extraprec=400)
    assert all(mp.im(r)<0 for r in roots)
    out=[]
    for a in range(1,b+1):
        s=mp.mpc(0)
        for j,r in enumerate(roots):
            w=mp.conj(r); den=mp.mpc(1)
            for l,r2 in enumerate(roots):
                den*=(w-r2)
                if l!=j: den*=(w-mp.conj(r2))
            s+=ev(P[a],w)**2/den
        out.append(mp.re(2j*mp.pi*s)/mp.pi)
    print(b,V,"max |I/pi-1|:",mp.nstr(max(abs(x-1) for x in out),3))
