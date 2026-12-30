a,ab,ap,bp=-.675,-.075,-.05,.55
roots={'E0':(-1.275,-.65),'E1':(-.675,-.05),'Y':(-.675,-.05),'S':(0,.56)}
def terms(root,k,l):
    s,L=roots[root]; out=[('root',L+a*k+ab*(l-k))]
    kk=max(k-1,0)
    if l-1-kk>=0: out.append(("a'",s+ap+a*kk+ab*(l-1-kk)))
    if l>k: out.append(("b'",s+bp+a*k+ab*(l-k-1)))
    return out
def mx(cases):
    best=max((v,r,k,l,n) for r,k,l in cases for n,v in terms(r,k,l)); return best
L=range(1,12)
P0=[('E0',0,l) for l in L]+[('E1',1,l) for l in L]+[('Y',1,l) for l in L]+[('S',2,l) for l in range(2,12)]
P1=[('E0',0,l) for l in L]+[('E1',0,l) for l in L]+[('Y',0,l) for l in L]+[('S',1,l) for l in range(2,12)]
P2=[(r,0,l) for r in roots for l in L]
for n,c in (('P0W',P0),('P1W',P1),('P2',P2)): print(n,mx(c))
# values: exponents of A,D with a=.4+A, b=.4+D ; A=-.85, D=-.45
A,D=-.85,-.45; av,bv=.4+A,.4+D; abv=max(av,bv)
print('values: P0W/A', max(A+abv, D+av, 2*av+ (D-.4-A) )-A, ' P1W/(A+D)', max(D+abv, (D-.4-A)+av+abv)-D)
