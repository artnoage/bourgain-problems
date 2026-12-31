# Lemma 5.4 in the linked model: the planes n(y*,R) = R_{x-y*} O_k span(b_1..b_p) for many right data at a time at which y* is at distance s from the p-sphere C.
# (1) they lie in one (p+1)-plane P (up to a small error) ; (2) their spread is ~ s ; (3) two of them determine P up to error/spread ; (4) P^perp transported = V
import sys, random
sys.argv=[sys.argv[0]]+(sys.argv[1:] or ['2'])
exec(open(sys.path[0]+'/group_model.py').read().split("for (kB,kA) in")[0])
def span_sum(U,W): return orth(U+W)
def test(kB,kA,steps):
    mB=redword('B',kB); l=El(mB)                       # bold l = (e_{u+1}..e_c) : B-letters, then j A-letters
    first=redword('A',1)
    for j in range(steps):
        pre=[('A',0,1),('A',1,1),('A',2,1),('A',0,1)][:j]
        ell=El(mB+pre); qs=ell.q                        # q_l ~ y_c
        BB=orth(SPH_p); w=list(vv(qs)); s=nrm(sub(w,proj(BB,w)))
        ns=[]
        for t in range(12):
            while True:
                k=redword('A',kA)
                if pre and k[0][1]==pre[-1][1] and k[0][2]==-pre[-1][2]: continue
                break
            K=El(k)
            Rs=[]
            while len(Rs)<p+1:
                R=redword('A',3)
                if R[0][1]==k[-1][1] and R[0][2]==-k[-1][2]: continue
                if any(R[0]==q[0] for q in Rs): continue
                Rs.append(R)
            xs=[El(R+redword('B',2)).p for R in Rs]
            b=[sub(J(sub(xs[i],K.q)),J(sub(xs[0],K.q))) for i in range(1,p+1)]
            t_=orth([Oap(K.O,h) for h in b]); xc=El(k+Rs[0]).p
            ns.append(orth([refl(sub(xc,qs),h) for h in t_]))
        # P: common (p+1)-plane; from the first two that differ most
        best=max(((incl(ns[a],ns[b_]),a,b_) for a in range(12) for b_ in range(a)),key=lambda z:z[0])
        U,W=ns[best[1]],ns[best[2]]
        M=matrix(U+W); u_,s_,v_=svd_r(M); P=[[v_[i,q] for q in range(d)] for i in range(p+1)]
        err=max(incl(n_,P) for n_ in ns)
        dmin=min(incl(ns[a],ns[b_]) for a in range(12) for b_ in range(a))
        # the 3-sphere span(C,y*): its tangent plane at y* must be P
        T=dir_at(SPH_p+[list(vv(qs))],qs)
        print(f'p={p}: y* at distance {f(s)} from C: spread max {f(best[0])}, min {f(dmin)}; all n in P up to {f(err)}; err/spread={f(err/best[0])}; next singular value of (n,n\')={f(s_[p+1]) if len(s_)>p+1 else None}; d(P,tangent of span(C,y*))={f(incl(P,T))}')
test(5,6,4)
