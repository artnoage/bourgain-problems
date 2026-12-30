"""Position of the non-real critical points whose level is closest to the circle: X_0 = double zero of disc_Y p, Y_0 = -B/2A.  Close to the real torus = the coin is close to a second fold (levels at distance ~ |delta|^(3/2) from the circle, never on it);
far from the real torus = the pair really crosses the circle."""
import sys
from findfold import *
mp.mp.dps=50
def quad(C,z,X):
    """p_C(X,Y;z) = A Y + B + E/Y at given X: coefficients by interpolation"""
    om=mp.expjpi(mp.mpf(2)/3); v=[]
    for q in range(3):
        Y=om**q; d=[X,1/X,Y,1/Y]; v.append(mp.det(mp.matrix(4,4)+mp.matrix([[(1 if i==j else 0)-z*d[i]*C[i,j] for j in range(4)] for i in range(4)])))
    return [sum(v[q]*om**(-q*l) for q in range(3))/3 for l in (1,0,-1)]
def disc(C,z,X):
    A,B,E=quad(C,z,X); return (B*B-4*A*E)*X*X
def node(C,w1):
    z=mp.sqrt(w1); pts=[mp.expjpi(mp.mpf(2)*j/5) for j in range(5)]; V=mp.matrix(5,5); b=mp.matrix(5,1)
    for i,p in enumerate(pts):
        for j in range(5): V[i,j]=p**j
        b[i]=disc(C,z,p)
    c=mp.lu_solve(V,b); r=mp.polyroots([c[4-j] for j in range(5)],maxsteps=200,extraprec=200); i,j=min(((i,j) for i in range(4) for j in range(i)),key=lambda t:abs(r[t[0]]-r[t[1]])); X=(r[i]+r[j])/2; A,B,E=quad(C,z,X)
    return X,-B/(2*A),abs(r[i]-r[j])
if __name__=="__main__":
    for s in map(int,sys.argv[1:]):
        C=cf(par(s)); w,lo,hi=alllevels(C); off=[x for x in w if abs(abs(x)-1)>=1e-12 and abs(x-1)>1e-9]; w1=min(off,key=lambda x:abs(abs(x)-1)); X,Y,e=node(C,w1)
        print("seed",s,"| |w_1|-1 | = %.2e"%abs(abs(w1)-1)," Im k = (%.4f, %.4f)"%(-mp.log(abs(X)),-mp.log(abs(Y)))," error of the double zero %.0e"%e, " -> ", "close to a second fold" if abs(mp.log(abs(X)))+abs(mp.log(abs(Y)))<.2 else "far from the real torus",flush=True)
