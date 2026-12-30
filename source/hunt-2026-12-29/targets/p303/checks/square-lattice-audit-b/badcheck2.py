"""Re-examination of the exceptional outputs of wall3.py in 60-digit arithmetic: all 16 critical points, real/non-real, phase types on both sides of w1 and in all phases, word."""
from wall3 import *
import re, glob, mpmath as mp
mp.mp.dps=60
def mpcoin(C):
    M=mp.matrix(4,4)
    for i in range(4):
        for j in range(4): M[i,j]=mp.mpc(C[i,j])
    # Newton polar iteration: exactly unitary to 60 digits
    for _ in range(8): M=(M+(M.H)**-1)/2
    d=mp.det(M); f=mp.exp(-1j*mp.arg(d)/4); return M*f,f
def mpminors(M):
    out={}
    for S in SUBS:
        if len(S)==0: out[S]=mp.mpc(1); continue
        A=mp.matrix(len(S),len(S))
        for a,i in enumerate(S):
            for b,j in enumerate(S): A[a,b]=M[i,j]
        out[S]=mp.det(A)
    return out
def mpq(m):
    q=[[[mp.mpc(0)]*3 for _ in range(3)] for _ in range(3)]
    for S,v in m.items():
        a=1+(0 in S)-(1 in S); b=1+(2 in S)-(3 in S); l=(1 in S)+(3 in S); q[a][b][l]+=(-1)**len(S)*v
    return q
def mpnewton(q,X,Y,w,it=80):
    X,Y,w=mp.mpc(X),mp.mpc(Y),mp.mpc(w)
    for _ in range(it):
        pX=[mp.mpc(1),X,X*X]; dX=[mp.mpc(0),mp.mpc(1),2*X]; eX=[0,0,2]; pY=[mp.mpc(1),Y,Y*Y]; dY=[mp.mpc(0),mp.mpc(1),2*Y]; eY=[0,0,2]; pw=[mp.mpc(1),w,w*w]; dw=[mp.mpc(0),mp.mpc(1),2*w]
        f=lambda u,v,t: mp.fsum(q[a][b][l]*u[a]*v[b]*t[l] for a in range(3) for b in range(3) for l in range(3))
        F=mp.matrix([f(pX,pY,pw),f(dX,pY,pw),f(pX,dY,pw)])
        J=mp.matrix([[f(dX,pY,pw),f(pX,dY,pw),f(pX,pY,dw)],[f(eX,pY,pw),f(dX,dY,pw),f(dX,pY,dw)],[f(dX,dY,pw),f(pX,eY,pw),f(pX,dY,dw)]])
        s=mp.lu_solve(J,F); X-=s[0]; Y-=s[1]; w-=s[2]
        if max(abs(s[0]),abs(s[1]),abs(s[2]))<mp.mpf(10)**(-50)*(1+abs(X)+abs(Y)): break
    return X,Y,w,max(abs(F[0]),abs(F[1]),abs(F[2]))
def mpcrit(q):
    D=[[mp.mpc(0)] for _ in range(5)]
    for a in range(3):
        for a2 in range(3): D[a+a2]=mpadd([D[a+a2],mpconv(q[a][1],q[a2][1]),mps(-4,mpconv(q[a][2],q[a2][0]))])
    e,d,c,b,a=D
    I=mpadd([mps(12,mpconv(a,e)),mps(-3,mpconv(b,d)),mpconv(c,c)])
    J=mpadd([mps(72,mpconv(mpconv(a,c),e)),mps(9,mpconv(mpconv(b,c),d)),mps(-27,mpconv(a,mpconv(d,d))),mps(-27,mpconv(e,mpconv(b,b))),mps(-2,mpconv(c,mpconv(c,c)))])
    P=mpadd([mps(4,mpconv(I,mpconv(I,I))),mps(-1,mpconv(J,J))])[4:21]
    r=mp.polyroots(P[::-1],maxsteps=2000,extraprec=600,error=False); out=[]
    for w in r:
        co=[mp.polyval(x[::-1],w) for x in D]; dco=[i*co[i] for i in range(1,5)]
        rr=mp.polyroots(dco[::-1],maxsteps=500,extraprec=300)
        rr=sorted(rr,key=lambda t:abs(mp.polyval(co[::-1],t))/(1+abs(t))**4)
        for X in rr[:2]:
            abc=[mp.fsum(q[a_][b_][l]*X**a_*w**l for a_ in range(3) for l in range(3)) for b_ in range(3)]
            Y=-abc[1]/(2*abc[2])
            try: s=mpnewton(q,X,Y,w)
            except ZeroDivisionError: continue
            if s[3]<mp.mpf(10)**-40 and not any(abs(s[0]-t[0])+abs(s[1]-t[1])+abs(s[2]-t[2])<mp.mpf(10)**-25 for t in out): out.append(s)
    return out
def mptype(q,w):
    """type of the real level curve at w on the circle, 60 digits"""
    z=mp.sqrt(w)
    co=[[mp.fsum(q[a][b][l]*w**l for l in range(3))*z**(a-1)*z**(b-1)/w for b in range(3)] for a in range(3)]   # coefficient of e^{i((a-1)k1+(b-1)k2)}, det=1: real on the torus
    al=[co[a][2] for a in range(3)]; be=[co[a][1] for a in range(3)]            # al(k1)=sum al_a e^{i(a-1)k1}
    # D = 4|al|^2 - be^2 as Laurent polynomial in e^{ik1} of degree 2
    alb=[mp.conj(al[2]),mp.conj(al[1]),mp.conj(al[0])]
    D=[mp.mpc(0)]*5
    for i in range(3):
        for j in range(3): D[i+j]+=4*al[i]*alb[j]-be[i]*be[j]
    ev=lambda P,k,s: mp.fsum(P[i]*mp.expj((i-s)*k) for i in range(len(P)))
    r=mp.polyroots(D[::-1],maxsteps=500,extraprec=300)
    ks=sorted([mp.arg(t)%(2*mp.pi) for t in r if abs(abs(t)-1)<mp.mpf(10)**-20])
    if not ks: return ('G' if ev(D,mp.mpf('0.3'),2).real<0 else 'N2'),len(ks)
    ov=[]
    for i in range(len(ks)):
        a=ks[i]; b=ks[(i+1)%len(ks)]+(2*mp.pi if i==len(ks)-1 else 0); m=(a+b)/2
        if ev(D,m,2).real>0:
            sa=mp.sign(ev(be,a,1).real); sb=mp.sign(ev(be,b,1).real)
            k2=-mp.arg(ev(al,m,1))+mp.acos(-ev(be,m,1).real/(2*abs(ev(al,m,1))))
            # sign of dP/dtheta (P/z^2 real), numerically by complex-step free difference in 60 digits
            h=mp.mpf(10)**-20; vals=[]
            for s in (1,-1):
                zz=z*mp.expj(s*h); ww=zz*zz
                vals.append(mp.fsum(q[A][B][l]*ww**l*(zz*mp.expj(m))**(A-1)*(zz*mp.expj(k2))**(B-1)/ww for A in range(3) for B in range(3) for l in range(3)).real)
            ov.append((sa!=sb,mp.sign(vals[0]-vals[1])))
    nc=[o[0] for o in ov]
    if len(ov)==1: return ('O' if not nc[0] else '?1nc'),len(ks)
    if len(ov)==2:
        if all(nc): return 'N',len(ks)
        if any(nc): return '?mixed',len(ks)
        return ('D' if ov[0][1]==ov[1][1] else 'G'),len(ks)
    return '?%d'%len(ov),len(ks)
def full(C,pt):
    M,f=mpcoin(C); q=mpq(mpminors(M)); x,y,z=pt; z=mp.mpc(z)/f; w1=z*z; w1=w1/abs(w1)
    cp=mpcrit(q); tol=mp.mpf(10)**-25
    real=[c for c in cp if abs(abs(c[0])-1)<tol and abs(abs(c[1])-1)<tol and abs(abs(c[2])-1)<tol]
    th=sorted(mp.arg(c[2])%(2*mp.pi) for c in real); n=len(th); types=[]
    for i in range(n):
        a=th[i]; b=th[(i+1)%n]+(2*mp.pi if i==n-1 else 0); types.append((mptype(q,mp.expj((a+b)/2))[0],b-a))
    non=[c for c in cp if c not in real and abs(abs(c[2])-1)<mp.mpf(10)**-9]
    dist=min(abs(mp.expj(t)-w1) for t in th); e=dist/3
    both=[mptype(q,w1*mp.expj(s*e))[0] for s in (-1,1)]
    return len(cp),n,types,both,dist,[(mp.nstr(abs(c[2])-1,3),mp.nstr(abs(c[2]-w1),3)) for c in non]
if __name__=='__main__':
    import sys
    for fn in ['out/wall3-%s.txt'%s for s in sys.argv[1:]]:
        seed=int(re.findall(r'-(\d+)\.txt',fn)[0]); need=set()
        for l in open(fn):
            m=re.match(r'(BAD|WORD) (\d) (\d+) ',l)
            if m: need.add((int(m.group(2)),int(m.group(3))))
        if not need: continue
        rng=np.random.default_rng(seed)
        for fam in (1,2):
            done=0
            while done<700:
                C,pt=wallcoin(rng,fam)
                if not balanced(C): continue
                done+=1
                if (fam,done) in need:
                    N,n,types,both,dist,non=full(C,pt)
                    print(seed,fam,done,'crit. points',N,'real',n,'dist %s'%mp.nstr(dist,3),'both sides',both,'word',' '.join(t for t,_ in types),'shortest phase',mp.nstr(min(l for _,l in types),3),'non-real near circle',non,flush=True)
