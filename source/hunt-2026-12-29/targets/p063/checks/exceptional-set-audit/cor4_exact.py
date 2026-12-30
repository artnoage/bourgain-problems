# Corollary 4: exact integers. alpha_+ by (5.1); alpha_- by v1 (3.1),(3.2) type choice (r_{l-1}p_{l-1} | q_l | r_l). kappa_l(1)=sup_theta |{ |q_l beta_{l-1}-theta|<=1/p_l }|.
from fractions import Fraction as Fr
import itertools
P=[17,257,4099]     # primes >= 16^l
def val_dist(p):    # distribution of i^2 mod p
    d={}
    for i in range(p): v=i*i%p; d[v]=d.get(v,0)+1
    return {v:Fr(c,p) for v,c in d.items()}
def kappa(dist,w):  # dist: list of (position in [0,1) as Fraction, mass); sup over closed arcs of length 2w
    pts=sorted(dist); m=len(pts); best=Fr(0); ext=pts+[(x+1,c) for x,c in pts]; j=0; s=Fr(0)
    for i in range(m):
        while j<i+m and ext[j][0]-pts[i][0]<=2*w: s+=ext[j][1]; j+=1
        best=max(best,s); s-=pts[i][1]
    return best
for sign in '+-':
    q=[None,4];r=[None];n=[1];Q=[1]; print('alpha_'+sign)
    for l,p in enumerate(P,1):
        nl=p*q[l]; rho_inv=2**(l+3)*nl
        if sign=='+':
            R=Q[l-1]*4**l
            while nl*R<2*rho_inv**l or (l>1 and nl*R<2*r[l-1]): R*=2
            rl=nl*R; qn=nl*R*(1+4**(l+1)*p)
        else:
            rl=q[l]*4**l*p*p
            while rl<4*rho_inv**l or (l>1 and rl<2**(l+2)*r[l-1]): rl*=2
            qn=rl*p
        # checks (S1),(S3),(R1)
        assert nl%n[l-1]==0 and q[l]%n[l-1]==0 and rl%Q[l-1]==0 and (rl*p)%Q[l-1]==0
        s3=Fr(n[l-1],q[l])+Fr(nl,rl)+Fr(Q[l-1],rl); assert s3<=6*Fr(1,4**l), s3*4**l
        assert Fr(2,rl)<=Fr(1,rho_inv**l)
        n.append(nl);r.append(rl);Q.append(rl*p);q.append(qn)
        # q_{l+1} beta_l mod 1 : contributions of phi_i, i<=l
        for i in range(1,l+1):
            c=Fr(qn,Q[i]); red=c-(c.numerator//c.denominator); exp=(Fr(1,P[i-1]) if (sign=='+' and i==l) else 0); assert red==exp,(i,l,red)
        w=Fr(1,P[l]) if l<len(P) else Fr(1,65537)
        if sign=='+': dist=[(Fr(v,p),m) for v,m in val_dist(p).items()]
        else: dist=[(Fr(0),Fr(1))]
        k=kappa(dist,w); print(f'  l={l} p_l={p}: q_(l+1) beta_l = {"v_l/p_l" if sign=="+" else "0"} mod 1 (exact); kappa_(l+1)(1)={float(k):.6f}, 4/p_l={4/p:.6f}, bits(q_(l+1))={qn.bit_length()}; ok={k<=Fr(4,p) if sign=="+" else k==1}')
