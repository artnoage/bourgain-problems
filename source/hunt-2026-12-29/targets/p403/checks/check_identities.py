# Exact-expectation floating-point check of the operator identities on the torus Z_3 x Z_2 with i.i.d. two-valued matrices.
# (Sanity check of algebra only; not used in any proof.)
import numpy as np, itertools
rng=np.random.default_rng(1)
n=(3,2); d=2; sites=list(itertools.product(range(n[0]),range(n[1]))); N=len(sites); idx={s:i for i,s in enumerate(sites)}
lam=0.15; q=1-lam
def rnd_sym():
    o,_=np.linalg.qr(rng.normal(size=(d,d))); ev=rng.uniform(lam,1,size=d); return o@np.diag(ev)@o.T
vals=[rnd_sym(),rnd_sym()]; probs=[0.3,0.7]
confs=list(itertools.product(range(2),repeat=N)); pr=np.array([np.prod([probs[c] for c in cf]) for cf in confs]); Nc=len(confs)
# gradient matrix (N*d) x N ; ordering field index = site*d + comp
G=np.zeros((N*d,N))
for s in sites:
    for i in range(d):
        t=list(s); t[i]=(t[i]+1)%n[i]
        G[idx[s]*d+i,idx[tuple(t)]]+=1; G[idx[s]*d+i,idx[s]]-=1
Lap=G.T@G   # = -Delta >=0
ew,ev=np.linalg.eigh(Lap)
def fscal(f): return ev@np.diag([f(w) for w in ew])@ev.T
Kop=G@fscal(lambda w: 1/w if w>1e-9 else 0)@G.T
def heat(t): return np.kron(fscal(lambda w:np.exp(-t*w)),np.eye(d))
I=np.eye(N*d)
Lk=lambda k:2.0**k*0.4
def S(k): return heat(Lk(k)**2/2)
def T(k): return Kop@(I-S(k)@S(k))
B=[]
for cf in confs:
    b=np.zeros((N*d,N*d))
    for s in sites: b[idx[s]*d:idx[s]*d+d,idx[s]*d:idx[s]*d+d]=np.eye(d)-vals[cf[idx[s]]]
    B.append(b)
def E(ops): return sum(p*o for p,o in zip(pr,ops))
def err(a,b): return np.abs(a-b).max()
# --- big space G = L^2(Omega; H): use orthonormal coordinates sqrt(pr)*h
m=N*d; big=Nc*m
def blk(ops):
    A=np.zeros((big,big))
    for c,o in enumerate(ops): A[c*m:(c+1)*m,c*m:(c+1)*m]=o
    return A
sq=np.sqrt(pr)
J=np.kron(sq.reshape(-1,1),I)      # isometry H -> constants
P=J@J.T; Q=np.eye(big)-P
def lift(A): return np.kron(np.eye(Nc),A)
k=1
Tk=T(k); Sk=S(k)
D=[b@np.linalg.inv(I-Tk@b) for b in B]; M=E(D); W=[x-M for x in D]
KB=lift(Kop); SB=lift(Sk); TB=lift(Tk); bB=blk(B); DB=blk(D); WB=blk(W)
X=KB@SB@Q
print('KQ = T-TP+X^2      ',err(KB@Q,TB-TB@P+X@X))
R=np.linalg.inv(np.eye(big)-X@DB@X)
A=J.T@bB@np.linalg.inv(np.eye(big)-KB@Q@bB)@J
C=J.T@(DB+DB@X@R@X@DB)@J
print('A = C(I-TA)        ',err(A,C@(I-Tk@A)))
R0=np.linalg.inv(np.eye(big)-X@lift(M)@X)
# H from X R0 X = Q H : compute H = K S^2 (1 - M K S^2)^{-1}
H=Kop@Sk@Sk@np.linalg.inv(I-M@Kop@Sk@Sk); HB=lift(H)
print('X R0 X = Q H       ',err(X@R0@X,Q@HB))
Ct=M+E([w@H@w for w in W])+E([w@H@w@H@w for w in W])
Y=X@WB@Q@HB@WB@J
print('C - C~ = Y*RY      ',err(C-Ct,Y.T@R@Y), ' size',np.abs(C-Ct).max())
E2=E([w@H@w for w in W]); E3=E([w@H@w@H@w for w in W])
T4=E([w@H@w@H@w@H@w for w in W])-E2@H@E2
T5=E([w@H@w@H@w@H@w@H@w for w in W])-E2@H@E3-E3@H@E2
Y3=X@WB@Q@HB@WB@Q@HB@WB@J
print('six-W expansion    ',err(C-Ct-T4-T5,Y3.T@R@Y3),' size',np.abs(Y3.T@R@Y3).max())
print('T4 via Q           ',err(T4,J.T@WB@Q@HB@WB@Q@HB@WB@Q@HB@WB@J))
# recursion
Ds={};Ms={};Ws={};Rs={}
for i in range(0,4):
    Ti=T(i); Rs[i]=[np.linalg.inv(I-Ti@b) for b in B]; Ds[i]=[b@r for b,r in zip(B,Rs[i])]; Ms[i]=E(Ds[i]); Ws[i]=[x-Ms[i] for x in Ds[i]]
for i in range(0,3):
    Ni=T(i+1)-T(i); Xi=E([Ws[i][c]@Ni@Ws[i+1][c] for c in range(Nc)])
    print('i',i,' M_{i+1}=M_i+M_iN_iM_{i+1}+Xi',err(Ms[i+1],Ms[i]+Ms[i]@Ni@Ms[i+1]+Xi), end='  ')
    e=0;e2=0
    for c in range(Nc):
        h1=rng.normal(size=m); h0=h1+Ni@Ds[i+1][c]@h1
        e=max(e,err(Rs[i][c]@h0,Rs[i+1][c]@h1))
        f1=(I+T(i+1)@Ms[i+1])@h1; f0=(I+T(i)@Ms[i])@h0
        e2=max(e2,err(f0-f1,(I+T(i)@Ms[i])@Ni@Ws[i+1][c]@h1-T(i)@Xi@h1))
    print('R_i h_i=R_{i+1}h_{i+1}',e,' f-identity',e2)
# telescoping of H
def Hkl(l): 
    Nkl=T(l)-Tk; return Nkl@np.linalg.inv(I-M@Nkl)
for l in range(1,5):
    Nl=T(l+1)-T(l); lhs=Hkl(l+1)-Hkl(l)
    rhs=np.linalg.inv(I-(T(l)-Tk)@M)@Nl@np.linalg.inv(I-M@(T(l+1)-Tk)); print('H telescoping',l,err(lhs,rhs))
print('H limit',err(Hkl(9),H)); print('spec A',np.linalg.eigvalsh((A+A.T)/2).min(),np.linalg.eigvalsh((A+A.T)/2).max(),'q',q)
