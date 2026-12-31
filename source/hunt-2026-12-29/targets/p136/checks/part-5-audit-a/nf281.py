# Lemma 28.1 (algebra): normal form of Lambda + eta H4 + eta^3 F8 + eta^4 F10 on a finite set of modes, steps j=2,3,4,5, exact.
# Checks: all h_i resonant (S=0), h_0 formula, h_1 = [1/2{H4,chi2}]_res, h_2 = [F8 + 1/3{{H4,chi2},chi2} + 1/6{{h0,chi2},chi2}]_res, {h0,chi3} without resonant part; also with F6 (30.6).
from poly import *
import random, sys
random.seed(11)
from math import factorial
def rG(d):
    g=[[Fr(0)]*d for _ in range(d)]
    for i in range(d):
        g[i][i]=Fr(random.randint(3*10**5,6*10**5),10**5+3)
        for j in range(i): g[i][j]=g[j][i]=Fr(random.randint(-10**5,10**5),10**5+3)
    return g
def split(P,G):
    res,non={},{}
    for k,c in P.items():
        O=Om(G,k)
        if O==0:
            assert all(x==0 for x in Smat(k)),('accidental resonance',k); res[k]=c
        else: non[k]=c
    return res,non
def rndF(A,j):
    R={}
    for k in allmono(A,j):
        if k in R: continue
        c=(Fr(random.randint(-5,5),3),Fr(random.randint(-5,5),3) if k[0]!=k[1] else Fr(0))
        R[k]=c; R[(k[1],k[0])]=(c[0],-c[1])
    return {k:c for k,c in R.items() if c!=(0,0)}
def run(A,lam,G,withF6=False,top=5):
    g={j:{} for j in range(2,top+1)}
    g[2]=H4(A,lam)
    if withF6: g[3]=rndF(A,3)
    g[4]=rndF(A,4)
    if top>=5: g[5]=rndF(A,5)
    F={j:dict(g[j]) for j in g}
    chi={}
    for j in range(2,top+1):
        res,non=split(g[j],G)
        chi[j]={k:cmul(c,(Fr(0),1/Fr(Om(G,k)))) for k,c in non.items()}
        new={i:dict(g[i]) for i in g}
        # G_i o Phi_j
        for i in range(2,top+1):
            P=g[i]; k=0
            while True:
                k+=1
                if i+k*(j-1)>top: break
                P=bracket(P,chi[j]); new[i+k*(j-1)]=add(new[i+k*(j-1)],scale(P,Fr(1,factorial(k))))
        # Lambda o Phi_j - Lambda
        P=add(res,g[j],-1)     # {Lambda,chi_j} = res - G_j
        k=1
        while 1+k*(j-1)<=top:
            new[1+k*(j-1)]=add(new[1+k*(j-1)],scale(P,Fr(1,factorial(k)))); k+=1
            if 1+k*(j-1)<=top: P=bracket(P,chi[j])
        g=new
        assert g[j]==res
    # formulas
    M2={}
    for a in A:
        for b in A:
            k=(tuple(sorted((a,b))),)*2; y=M2.get(k,(Fr(0),Fr(0))); M2[k]=(y[0]+Fr(lam),y[1])
    h0=add(M2,{((a,a),(a,a)):(Fr(lam)/2,Fr(0)) for a in A},-1)
    assert g[2]==h0
    HX=bracket(H4(A,lam),chi[2])
    h1=add(scale(HX,Fr(1,2)),F[3]); assert split(h1,G)[0]==g[3]
    h2=add(add(F[4],scale(bracket(HX,chi[2]),Fr(1,3))),scale(bracket(bracket(h0,chi[2]),chi[2]),Fr(1,6)))
    if withF6: h2=add(h2,bracket(F[3],chi[2]))
    assert split(h2,G)[0]==g[4]
    assert split(bracket(h0,chi[3]),G)[0]=={}
    return {j:len(g[j]) for j in g}
if __name__=="__main__":
  for (d,A) in ((2,[(0,0),(1,0),(0,1),(1,1),(2,1)]),(2,[(0,0),(0,2),(1,1),(0,1),(1,0),(1,2)]),(1,[(0,),(1,),(2,),(3,),(4,)]),(3,[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1)])):
      for wf in (False,True):
          top=5 if len(A)<=5 else 4
          print('d',d,'modes',len(A),'with F6' if wf else 'without F6','top degree',2*top,'numbers of resonant monomials h_0..:',run(A,Fr(random.choice([1,-2,3]),random.choice([1,2,5])),rG(d),wf,top)); sys.stdout.flush()
