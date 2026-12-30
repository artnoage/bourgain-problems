"""I_4 fibres over the circle (w1 /= 0): coins with P(k1,k2) = z^{-2} p_C = A(k1)B(k2) at one level. Test of Lemma 6.1 (b),(c) and of 'at most 4 critical points per level'."""
from coinfix import *
from scipy.linalg import expm
from collections import Counter
import sys
BASIS=[]
for a in range(4):
    for b in range(a,4):
        H=np.zeros((4,4),complex)
        if a==b: H[a,a]=1; BASIS.append(H)
        else:
            H[a,b]=H[b,a]=1; BASIS.append(H); H=np.zeros((4,4),complex); H[a,b]=1j; H[b,a]=-1j; BASIS.append(H)
def realmat(C,th):
    """real 3x3 matrix of P in (1,cos,sin)x(1,cos,sin); det C = 1 assumed after normalisation, z = e^{i th/2}"""
    d=np.linalg.det(C); z=np.exp(1j*th/2)/np.exp(1j*np.angle(d)/4)*1.0
    C1=C; q=qcoef(C1); w=z*z
    co=np.einsum('ijk,k->ij',q,np.array([1,w,w*w]))       # X^i Y^j of XYp ; X = z e^{ik1}
    Z=np.array([1/z,1,z]); c=co*Z[:,None]*Z[None,:]/w      # coefficients of e^{i(a k1+b k2)}, a,b=-1..1, of p
    c=c/np.sqrt(np.linalg.det(C)+0j)
    # basis change e^{ik}=cos+i sin
    M=np.array([[0,1,0],[1,0,1],[-1j,0,1j]])               # rows: 1,cos,sin ; columns e^{-ik},1,e^{ik}
    R=M@c@M.T
    return R
def F(C,th,mode):
    R=realmat(C,th)
    if abs(R.imag).max()>abs(R.real).max(): R=R/1j
    R=R.real
    n2=(R*R).sum()
    return np.array([R[i,j]*R[k,l]-R[i,l]*R[k,j] for i in range(3) for k in range(i) for j in range(3) for l in range(j)])/n2,R
def solve(rng,it=30):
    C=haar(rng); th=2*np.pi*rng.random()
    for _ in range(it):
        f,R=F(C,th,0)
        if abs(f).max()<2e-15: break
        J=[]
        h=1e-6
        for H in BASIS: J.append((F(C@(np.eye(4)+1j*h*H),th,0)[0]-F(C@(np.eye(4)-1j*h*H),th,0)[0])/(2*h))
        J.append((F(C,th+h,0)[0]-F(C,th-h,0)[0])/(2*h)); J=np.array(J).T
        s=np.linalg.lstsq(J,-f,rcond=1e-5)[0]; n=np.linalg.norm(s); s=s*min(1,0.3/n)
        C=C@expm(1j*sum(a*H for a,H in zip(s[:16],BASIS))); th+=s[16]
        U,_,V=np.linalg.svd(C); C=U@V
    f,R=F(C,th,0)
    if abs(f).max()>1e-13 or abs(R).max()<0.02: return None
    U,S,V=np.linalg.svd(R); A=U[:,0]*S[0]; B=V[0]
    ty=lambda A: 'real' if abs(A[0])<np.hypot(A[1],A[2]) else 'non'
    marg=min(abs(abs(A[0])/np.hypot(A[1],A[2])-1),abs(abs(B[0])/np.hypot(B[1],B[2])-1))
    return C,th,ty(A),ty(B),marg
def dist_m(C):
    m=minors(C); e=[abs(m[s]) for s in ((0,2),(0,3),(1,2),(1,3))]+[abs(C[i,j]) for i in range(4) for j in range(4) if (i<2)!=(j<2)]
    e+= [abs(np.linalg.det(C[np.ix_(a,b)])) for a,b in (((0,2),(1,2)),((1,2),(0,2)),((2,0),(3,0)),((3,0),(2,0)))]
    return min(e)
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); cnt=Counter(); got=0; tr=0
    while got<N:
        tr+=1; s=solve(rng)
        if s is None: continue
        C,th,a,b,marg=s
        if dist_m(C)<0.03 or marg<0.02: continue
        got+=1
        f=np.exp(-1j*np.angle(np.linalg.det(C))/4); w1=np.exp(1j*th)*np.exp(-1j*np.angle(np.linalg.det(C))/2)/1.0
        # level of the normalised coin C f (det 1): z1 = z/f with z = e^{i th/2}/(phase of det)^{1/4}
        z=np.exp(1j*th/2)/np.exp(1j*np.angle(np.linalg.det(C))/4); z1=z/f; w1=z1*z1
        for eps in (1e-3,1e-2):
            H=sum(rng.normal()*h for h in BASIS); C2=C@expm(1j*eps*H/np.linalg.norm(H)); K=Coin2(C2)
            if K.dup: cnt['dup']+=1; continue
            rad=30*eps
            near=[(X,Y,w) for X,Y,w,e in K.cp if abs(w-w1)<rad]
            re_=[1 for X,Y,w in near if abs(abs(w)-1)<1e-7 and abs(abs(X)-1)<1e-7 and abs(abs(Y)-1)<1e-7]
            rest=min([abs(w-w1) for X,Y,w,e in K.cp if abs(w-w1)>=rad]+[9])
            # types of phases near w1: all phases which meet the arc |w-w1|<rad, and types at both ends
            tl=K.phase_type(w1*np.exp(-1j*rad))[0]; trr=K.phase_type(w1*np.exp(1j*rad))[0]
            ok,fm,L=check(K)
            cnt[(eps,a+'/'+b,'near %d real %d'%(len(near),len(re_)),tuple(sorted((tl,trr))),'word ok %s'%ok)]+=1
    print('tries',tr)
    for k,v in sorted(cnt.items(),key=str): print(v,k)
