"""exact first-return data of the triangular-lattice walk with coin C_* = (1/3)[[1,2,2],[2,-2,1],[2,1,-2]].
Literal propagation in integers (amplitudes times 3^n)."""
from fractions import Fraction as F
C=[[1,2,2],[2,-2,1],[2,1,-2]]; V=[(-1,-1),(1,0),(0,1)]
def run(N,monitored):
    """list of (n, 3x3 matrix) with matrix[i][c] = amplitude at the origin, channel i, start channel c"""
    out={n:[[0]*3 for _ in range(3)] for n in range(1,N+1)}
    for c in range(3):
        st={(0,0):[1 if i==c else 0 for i in range(3)]}
        for n in range(1,N+1):
            new={}
            for (a,b),s in st.items():
                for i in range(3):
                    t=C[i][0]*s[0]+C[i][1]*s[1]+C[i][2]*s[2]
                    if t:
                        p=(a+V[i][0],b+V[i][1])
                        if max(abs(p[0]),abs(p[1]),abs(p[0]-p[1]))<=N-n or p==(0,0):   # cannot come back otherwise
                            new.setdefault(p,[0,0,0])[i]+=t
            o=new.get((0,0),[0,0,0])
            for i in range(3): out[n][i][c]=o[i]
            if monitored: new.pop((0,0),None)
            st=new
    return out
def RN(N):
    a=run(N,True); R=[[F(0)]*3 for _ in range(3)]
    for n,m in a.items():
        for i in range(3):
            for j in range(3): R[i][j]+=F(sum(m[k][i]*m[k][j] for k in range(3)),9**n)
    return R
if __name__=="__main__":
    for N in (30,60):
        R=RN(N); print(N,[[float(x) for x in r] for r in R])
