# exact test of the rank formula used in my second derivation: rank_K of (t^b f_i) = dim P_k - e1'e2' (m=2), and Lemma 14b recursion (symbolic)
import random, itertools
from fractions import Fraction as F
from math import comb
random.seed(3)
def monos(nv,k): return [a for a in itertools.product(range(k+1),repeat=nv) if sum(a)<=k]
P=(1<<61)-1
def rank_mod(M):
    M=[r[:] for r in M]; rk=0; rows=len(M); cols=len(M[0])
    for c in range(cols):
        piv=next((r for r in range(rk,rows) if M[r][c]%P),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; inv=pow(M[rk][c],P-2,P); M[rk]=[x*inv%P for x in M[rk]]
        for r in range(rows):
            if r!=rk and M[r][c]: 
                f=M[r][c]; M[r]=[(x-f*y)%P for x,y in zip(M[r],M[rk])]
        rk+=1
    return rk
def sub(poly,x,y,w1,w2,s,w):
    # polynomial in (t1,t2) of Pi(t1, x+t1 w1-w, t2, y+t2 w2-s) mod P
    A=(x-w)%P; B=(y-s)%P; out={}
    for (a,b,c,d),co in poly.items():
        for i in range(b+1):
            for j in range(d+1):
                k=(a+i,c+j); out[k]=(out.get(k,0)+co*comb(b,i)*pow(w1,i,P)*pow(A,b-i,P)*comb(d,j)*pow(w2,j,P)*pow(B,d-j,P))%P
    return {k:v for k,v in out.items() if v}
def test(P1,P2,k,name):
    x,y,w1,w2,s,w=[random.randrange(1,P) for _ in range(6)]
    f=[sub(P1,x,y,w1,w2,s,w),sub(P2,x,y,w1,w2,s,w)]
    e=[max(sum(m) for m in g) for g in f]
    cols={m:i for i,m in enumerate(monos(2,k))}; M=[]
    for g,ei in zip(f,e):
        for b in monos(2,k-ei):
            r=[0]*len(cols)
            for m,v in g.items(): r[cols[(m[0]+b[0],m[1]+b[1])]]=v
            M.append(r)
    rk=rank_mod(M); print("%-46s e'=%s k=%d: codim=%d, e1'e2'=%d %s"%(name,e,k,len(cols)-rk,e[0]*e[1],"OK" if len(cols)-rk==e[0]*e[1] else "FAIL"))
rp=lambda e:{m:random.randrange(1,P) for m in monos(4,e)}
for e1,e2 in [(1,1),(1,2),(2,2),(2,3),(3,3)]:
    test(rp(e1),rp(e2),e1+e2+1,"random (%d,%d)"%(e1,e2))
# structured examples: j1=j2 and m-l=const ; the parabola example ; component independent of a coordinate
test({(1,0,0,0):1,(0,0,1,0):P-1},{(0,1,0,0):1,(0,0,0,1):P-1,(0,0,0,0):5},4,"a1=a3, a2=a4-5 (generic w1,w2)")
test({(1,0,0,0):1,(0,0,2,0):P-2,(0,0,1,1):P-2},{(0,1,0,0):1,(0,0,2,0):P-1,(0,0,0,2):P-1,(0,0,0,0):1},6,"a1=2a3^2+2a3a4, a2=a3^2+a4^2-1")
test({(1,0,0,0):1,(0,0,0,0):7},rp(2),5,"a1=-7, random quadric")
