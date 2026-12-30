# Isolated unit square 1-2-3-4-1, V=(p+a, q+b, p-a, q-b): local form of f = r_+ + r_- - e_1 - e_2
import mpmath as mp
mp.mp.dps = 60
def eig(p,q,a,b):
    v=[p+a,q+b,p-a,q-b]
    H=mp.zeros(4)
    for i in range(4):
        H[i,i]=v[i]
        H[i,(i+1)%4]=1; H[(i+1)%4,i]=1
    E,Q=mp.eigsy(H)
    return E,Q
def f(p,q,a,b):
    E,Q=eig(p,q,a,b)
    # antisymmetric-type vectors: weight on symmetric subspace small
    w=[]
    for k in range(4):
        s=((Q[0,k]+Q[2,k])**2+(Q[1,k]+Q[3,k])**2)/2
        w.append((s,k))
    w.sort()
    anti=[w[0][1],w[1][1]]; sym=[w[2][1],w[3][1]]
    val=E[sym[0]]+E[sym[1]]-E[anti[0]]-E[anti[1]]
    g=[Q[x,sym[0]]**2+Q[x,sym[1]]**2-Q[x,anti[0]]**2-Q[x,anti[1]]**2 for x in range(4)]
    return val,g
for (p,q) in [(mp.mpf(10),mp.mpf(37)),(mp.mpf(3),mp.mpf('3.7')),(mp.mpf(100),mp.mpf(20))]:
    v0,g0=f(p,q,mp.mpf(0),mp.mpf(0))
    print("p,q",p,q," f(0)=",mp.nstr(v0,5)," max|grad|=",mp.nstr(max(abs(x) for x in g0),5))
    for h in ['1e-3','1e-6']:
        h=mp.mpf(h)
        for (s,t) in [(1,0),(0,1),(1,1),(2,1)]:
            a=h*s;b=h*t
            v,g=f(p,q,a,b)
            pred=(p-q)*(a*a-b*b)/2
            print("  a,b=",mp.nstr(a,3),mp.nstr(b,3)," f=",mp.nstr(v,12)," (p-q)(a^2-b^2)/2=",mp.nstr(pred,12))
