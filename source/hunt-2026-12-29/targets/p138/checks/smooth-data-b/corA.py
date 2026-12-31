# [Q, (A.4)]: ||a|^e+|b|^e-|c|^e-|d|^e|>=2 for a+b=c+d, {a,b}!={c,d}, all modes |.|<=R, several e>=2 (exact for integers e, high precision else)
from mpmath import mp, mpf
mp.dps=40
R=30
for e in (2,2.01,2.5,3,3.7,4,5.5,8):
    P={n:(mpf(abs(n))**mpf(e) if n else mpf(0)) for n in range(-3*R,3*R+1)}
    m=mpf('inf');arg=None
    for a in range(-R,R+1):
        for b in range(a,R+1):
            for c in range(-R,R+1):
                d=a+b-c
                if d<c or abs(d)>3*R: continue
                if (a,b)==(c,d): continue
                v=abs(P[a]+P[b]-P[c]-P[d])
                if v<m: m=v;arg=(a,b,c,d)
    print(e,mp.nstr(m,12),arg)
