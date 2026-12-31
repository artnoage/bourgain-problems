"""B_3 (by (5.7),(5.8), K from a Puiseux fit of the directly integrated M) for the 16 images of the coin of 8.2 under the symmetries of Lemma 4.1.
For sigma'=+1 (second derivative transversal to ker H negative) B_3(C):=conj B_3(conj C)."""
import sys, itertools, mpmath as mp
import localdata as ld
from drv import head,run
from test52_t0 import phi_k
import b3
mp.mp.dps=80
PEW=mp.matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]]); PNS=mp.matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]]); PSW=mp.matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
s2=mp.sqrt(2); F=mp.matrix([[1/s2,0,mp.mpf(1)/2],[-1/s2,0,mp.mpf(1)/2],[0,1/s2,-mp.mpf(1)/2],[0,-1/s2,-mp.mpf(1)/2]])
def cc(M): return M.apply(mp.conj)
def pattern(C):
    I=mp.mpc(0,1); Cpp=F.H*C*F; K=I*(mp.eye(3)+Cpp)*mp.inverse(mp.eye(3)-Cpp)
    p,q,x,y=mp.re(K[0,0]),mp.re(K[1,1]),mp.re(K[0,1]),mp.im(K[0,1]); sg=1 if p>0 else -1
    # Re K'=sg*g g^T; e with g.e=0, e1>0
    e=(mp.mpf(1),-p/x); s3=mp.im((e[0]*K[2,0]+e[1]*K[2,1])/s2)
    return (sg,int(mp.sign(e[1])),int(mp.sign(y)),int(mp.sign(s3))),e
def B3of(C,e):
    h=mp.sqrt(e[0]**2+e[1]**2); ld.e=(e[0]/h,e[1]/h); ld.n=(-e[1]/h,e[0]/h)
    ld.Be=[ld.e[0]*ld.Z1[m]+ld.e[1]*ld.Z2[m] for m in range(4)]; ld.Bn=[ld.n[0]*ld.Z1[m]+ld.n[1]*ld.Z2[m] for m in range(4)]
    E,U=ld.eig_series(C,ld.uvec)
    if E[(3,0)]<0:      # orientation of xi
        ld.e=tuple(-c for c in ld.e); ld.Be=[-c for c in ld.Be]; E,U=ld.eig_series(C,ld.uvec)
    assert E[(0,2)]>0 and E[(3,0)]>0
    ld.E,ld.U=E,U; L=ld.local()
    exps=sorted(set(range(-1,40,2))|set(range(0,40,6)))[:26]; n=len(exps)
    z=[(mp.mpf('0.23')+mp.mpf('0.15')*mp.cos(mp.pi*(2*j+1)/(2*n)))*mp.expj(mp.pi/12) for j in range(n)]
    H=head(C,240,64)
    for w in z: s=w**6; H.append("M %s %s"%(mp.nstr(s.real,75),mp.nstr(s.imag,75)))
    M=run(H); V=mp.matrix(n,n)
    for i in range(n):
        for j,ex in enumerate(exps): V[i,j]=z[i]**ex
    Vi=mp.inverse(V); K=mp.matrix(4,4)
    for i in range(n): K+=Vi[1,i]*M[i]
    assert exps[1]==0
    mp.mp.dps=50
    N=b3.Ncoef(K,L["u0"],L["u1"],L["u2"],L["w1"],n1=48,n2=12); B=b3.Bk(N,3); b2=mp.norm(b3.Bk(N,2)); mp.mp.dps=80
    return B,b2,E[(3,0)]
seen=set(); base=None
for ops in itertools.product((0,1),repeat=4):
    C=ld.C0.copy() if base is None else base.copy()
    if base is None: base=C.copy()
    G=mp.eye(4)
    for o,P in zip(ops[:3],(PEW,PNS,PSW)):
        if o: C=P*C*P.T; G=P*G
    if ops[3]: C=cc(C)
    pat,e=pattern(C)
    if pat in seen: 
        print("ops",ops,"pattern",pat,"already seen"); continue
    seen.add(pat)
    Cu=cc(C) if pat[0]>0 else C
    pat2,e2=pattern(Cu)
    B,b2,q3=B3of(Cu,e2)
    if pat[0]>0: B=cc(B)
    if ops==(0,0,0,0): Bbase=B.copy()
    Bpred=G*(cc(Bbase) if ops[3] else Bbase)*G.T
    ev=mp.eigh((B+B.H)/2,eigvals_only=True)
    print("ops",ops,"pattern (sigma',s,y,s3)",pat," eig",[mp.nstr(x,9) for x in ev]," |B_2|",mp.nstr(b2,2)," |B_3-g B_3 g^-1|",mp.nstr(mp.norm(B-Bpred),3),flush=True)
print("patterns seen:",len(seen))
