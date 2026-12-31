import itertools, sympy as sp
from thimble2 import gram
H=sp.Rational(1,2)
def expected(names):
    G=sp.zeros(len(names))
    for a,x in enumerate(names):
        for b,y in enumerate(names):
            if x[0] in 'abc' and y[0] in 'abc':
                v = -2 if x==y else (1 if x[1]==y[1] and {x[0],y[0]} in ({'a','b'},{'b','c'}) else 0)
            elif {x[0],y[0]}=={'h','b'}: v = 1 if x[1]==y[1] else 0
            elif x[0]==y[0]=='h': v = -H if x==y else H
            elif x[0]==y[0]=='g': v = -H if x==y else H
            else: v=0
            G[a,b]=v
    return G
cnt=0
for s,eps in ((1,-1),(-1,1)):
    for q in itertools.product(range(5),repeat=4):
        if 8+2*sum(q)>16: continue
        letters,r,integral,even,sg,d,names,G=gram(q,s,eps)
        assert integral and even and sg==(2,18,2) and set(d)=={0,1}, (q,sg,set(d))
        E=expected(names)
        ok=False
        for sr1,sr2,sh1,sh2,sg2 in itertools.product((1,-1),repeat=5):
            sgn={'a1':sr1,'b1':sr1,'c1':sr1,'h1':sh1,'a2':sr2,'b2':sr2,'c2':sr2,'h2':sh2,'g1':1,'g2':sg2}
            D=sp.diag(*[sgn[n] for n in names])
            if D*G*D==E: ok=True;break
        assert ok,(q,names,G)
        cnt+=1
print('all words verified:',cnt)
