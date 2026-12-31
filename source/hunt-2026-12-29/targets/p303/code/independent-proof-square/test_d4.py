"""K_1..K_4 from the exact loop integral (independent of cert_cond) and D4 from them"""
from test_pair import *
from cert_c0cond import D4
def det4(M): return mp.det(M)
def D4mp(KK,sc=1):
    de=[mpf(0)]*6
    for i in range(4):
        for j in range(4):
            if i+j+2<=4: de[i+j+2]+=(KK[i][0,0]*KK[j][1,1]-KK[i][0,1]*KK[j][1,0]).real
    rows=[[KK[k][0,0].real/sc**(k+1),KK[k][1,1].real/sc**(k+1),2*KK[k][0,1].real/sc**(k+1),-2*KK[k][0,1].imag/sc**(k+1),-de[k+1]/sc**(k+1)] for k in range(4)]
    n=[(-1)**j*det4(matrix([[r[i] for i in range(5) if i!=j] for r in rows])) for j in range(5)]
    return n[0]*n[1]-n[2]**2-n[3]**2,n
if __name__=='__main__':
    for n,c in L6().items():
        x,Delta,al,d=run(n,c); t=mpf(10)**(-14); N=16; rho=mpf('0.01'); vals=[]
        for k in range(N):
            lam=rho*mp.expjpi(2*mpf(k)/N); D=Delta(t,lam/t); vals.append((lam,matrix([[D[i+2,j+2] for j in (0,1)] for i in (0,1)])/(t**3*2j*pi)))
        KL=[sum((v*l**(-m) for l,v in vals),matrix(2,2))/N/(m+1) for m in range(4)]; KC=[m_(k) for k in x['KK'][:4]]
        err=[mp.nstr(max(abs((KL[m]-KC[m])[i,j]) for i in (0,1) for j in (0,1))/max(abs(KC[m][i,j]) for i in (0,1) for j in (0,1)),3) for m in range(4)]
        sc=abs(KC[0][0,1])+abs(KC[0][0,0])+abs(KC[0][1,1]); a,na=D4mp(KL,sc); b,nb=D4mp(KC,sc); Db,_=D4(x['KK'][:4])
        print('%-22s'%n,'rel.err K_1..K_4',err,'D4 loop',mp.nstr(a,8),'cert(mp)',mp.nstr(b,8),'ball',Db.str(6),'normalised D4/|n|^2',mp.nstr(b/sum(z*z for z in nb[:4]),5))
