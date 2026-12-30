# Same tests as t2, t3 with the extreme actions of Theorem 1: I_k=k^{-M}(1/2..1), M=620, and with increasing order as well.
src=open('t3_subst.py').read()
src=src.replace("random.seed(11)","""random.seed(77)
mp.mp.dps=900
def rsys(N):
    M=620
    I=[mp.mpf(random.uniform(.5,1))*mp.mpf(k+1)**(-M) for k in range(N)]
    if random.random()<.3: I=I[::-1]
    p=[mp.mpf(k+1) for k in range(N)]
    g=[mp.mpf(max(1,(k+1)**random.choice([0,1.2,3]))) for k in range(N)]
    return Sys(N,I,p,g)
""")
exec(src)
