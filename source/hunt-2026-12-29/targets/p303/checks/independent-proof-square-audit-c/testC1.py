from testC import *
for case,kind in [(1,'saddle'),(1,'ext'),(2,'saddle')]:
    m=ExactModel(21,case,kind)
    d1=0.02; t=1e-3
    R=Rs(m,t,d1); I=Iint(m,t,d1)
    print(case,kind,'|N| bounded: ',np.abs(I).max()/(2*d1),' Herm defect',norm(R-H(R)))
    # scaling of Delta blocks in the domain
    for t,L in [(1e-3,np.log(1e-3)),(1e-4,-9.2+300j),(1e-4,-9.2+1500j),(1e-5,-11.5+2e3j)]:
        D=DeltaT(m,t,L); aL=abs(L); om=1/aL if case==1 else 1/aL+abs(t)
        if case==1: b=[t*aL**-4,t**2*aL**-2,t**3]
        else: b=[t*aL**-2*om**2,t**2/aL*om**2,t**3*om**2]
        print('   t=%.0e L=%s |tL|=%.2g |t^2L|=%.2g'%(t,L,t*aL,t*t*aL),' ratios xx,xf,ff to bounds (6.9)/(6.10): %.3g %.3g %.3g'%(norm(D[:2,:2])/b[0],norm(D[:2,2:])/b[1],norm(D[2:,2:])/b[2]))
