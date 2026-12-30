"""Parameter inequalities (5.2), (5.3) and Section 6 for sample constants, for growing L=log(1/mu)."""
from math import log, floor, ceil, sqrt, exp
def sec52(L,p,Cs,g,al):
    c0=1/(48*p*Cs); K=floor(c0*L/log(L))
    if K<1: return None
    m=2*p*K+2; lt=K*ceil(log(L))*L; r=ceil(2/g*lt); R=8*(K+1)*r; ell=40*R*ceil(L*L); logT=K*L/4-log(8)
    lg0=-(10/al)*log(R)
    n=2*ell+1
    chk={
     'K>=9':K>=9,'m<=L':m<=L,'logR<=3logL':log(R)<=3*log(L),'L/4<=R':L/4<=R,'R<=L^3/10':R<=L**3/10,
     'ell/8+..<=L^5':ell/8+2*r+R+2<=L**5,'C*m logR<=L/4':Cs*m*log(R)<=L/4*(1+1e-12),
     'R-2Kr>=r':R-2*K*r>=r,'(2K+1)r<=R/2':(2*K+1)*r<=R/2,'ell>=8(2R+1)':ell>=8*(2*R+1),
     '12mn theta<=min(kappa,g0)':log(12*m*n)-lt<=min(-L/4,lg0),
     'n<=mu^-1/(32(p+1))':log(n)<=L/(32*(p+1)),
     '4(pK+1)<=mu^-1/16':log(4*(p*K+1))<=L/16,
     'T K n^{p+3} theta<=mu^{p+1}/12':logT+log(K)+(p+3)*log(n)-lt<=-(p+1)*L-log(12),
     'L^2>=8 logT':L*L>=8*logT, 'logT>=c0/8 L^2/logL':logT>=c0/8*L*L/log(L),
    }
    return K,m,R,ell,chk
def sec54(L,p,Cs,g,al):
    c0=1/(48*p*Cs); K=floor(c0*L/log(L)); a=5/al
    if K<1: return None
    m=2*p*K+2; lt=(K+2)*L; r=ceil(2/g*lt); R=8*(K+1)*r; n=2*R+1
    ldelta=max(log(2)+(1+a)*log(n)-(K+1)*L/2,(1.5+a)*log(n)+log(K)-(K+2)*L)+log(2)
    A3=2*2.718281828*(2*R+3)
    chk={'16/g K^2 L<=R':16/g*K*K*L<=R,'R<=40/g K^2L':R<=40/g*K*K*L,'40/gK^2L<=L^3':40/g*K*K*L<=L**3,
     'C*m logR<=L/4':Cs*m*log(R)<=L/4*(1+1e-12),
     '(6R+3)R^-3/2 small':(6*R+3)*R**-1.5<0.01,
     '10A3 delta<=s^{K/2}':log(10*A3)+ldelta<=-K*L/2,
     '10[2(R+1)+2A3CU]<=L^{3a+7}':log(20*(R+1)+20*A3*4)+(1+a)*log(n)<=(3*a+7)*log(L),
     'X*<=L^6':(4*L*L+4)*(2*L**3+1)<=L**6}
    return K,m,R,chk
def sec6(L,P,Cs,g,al):
    c1=1/(24*P*Cs); K=floor(c1*L/log(L)); a=4/al
    if K<1: return None
    m=P*K; lt=(K+2)*L; r=ceil(2/g*lt)+1; R=8*(K+1)*r; n=2*R+1;n1=2*R+5; logT=K*L/10
    chk={'L<=R<=L^3':L<=R<=L**3,'logR<=3logL':log(R)<=3*log(L),'C*m logR<=L/8':Cs*m*log(R)<=L/8*(1+1e-12),'K>20':K>20,
     'varpi<=s^1/4':log(K)+2*log(n1)-3*L/8<=-L/4,'delta<=s^{K/5}':log(2*K)+(3+a)*log(n1)-K*L/4<=-K*L/5,
     '1/eta<=mu^{-K/20}':(2+a)*log(n1)+log(1000)<=K*L/20,
     '(k+3)(2R+1)<=L^6':(L**2.5+4)*(2*L**3+1)<=L**6,'logT<=L^2':logT<=L*L,'5logT..<=L^2.5/2':4*logT+log(3)<=L**2.5/2,
     'L^6<=T/2':6*log(L)+log(2)<=logT,'Z+R+2<=L0/2':log(2)+logT<=2*logT-log(2)}
    return K,m,R,chk
for name,f,q in (('5.2',sec52,1),('5.2 p=3',sec52,3),('5.4',sec54,1),('6',sec6,4)):
    for (Cs,g,al) in ((1,1,1),(10,0.1,0.5)):
        first=None;last_bad=None
        L=10.0
        bad=[]
        while L<1e9:
            z=f(L,q,Cs,g,al)
            ok=z is not None and all(z[-1].values())
            if not ok: last_bad=(L,None if z is None else [k for k,v in z[-1].items() if not v])
            L*=1.05
        print(name,'C*,g,alpha=',Cs,g,al,'last failure at L=',None if last_bad is None else ('%.3g'%last_bad[0],last_bad[1]))
        z=f(1e8,q,Cs,g,al); print('   at L=1e8: K=%d m=%d R=%.3g'%(z[0],z[1],z[2]))
# end of proof of (i): inversion
print('inversion: -log M bound 2j log2 against (log t loglog t)^{1/2}')
c0=1/48
for j in (10**4,10**5,10**6,10**7,10**9,10**12):
    L=(j-1)*log(2); K=floor(c0*L/log(L)); lt=K*L/4-log(8)
    print(j, '%.4g'%lt, 'ratio %.4f'%(2*j*log(2)/sqrt(lt*log(lt))), 'log t>=j:',lt>=j)
print('limit of the ratio: 2*(4/c0*1/2)^{1/2} =', 2*(4/c0/2)**.5)
