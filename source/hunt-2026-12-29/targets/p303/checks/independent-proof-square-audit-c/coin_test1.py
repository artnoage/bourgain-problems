from coin import *
mp.mp.dps=60
mpf=mp.mpf
cases={}
a,b=mpf('0.8'),mpf('1.1')
r0=(mpf('0.45'),mpf('-0.6')); eta=(mpf('0.4'),mpf('-0.7'))
cases['A SS-']=(coin_from_K(a,b,classA(a,b,mpf('0.9'),mpf('-0.7'),mpf('0.3'),mpf('0.5'),eta,r0)),[(mpf(0),mpf(0)),k_from_r0(a,b,r0)])
cases['A SS+']=(coin_from_K(a,b,classA(a,b,mpf('0.6'),mpf('0.5'),mpf('0.9'),mpf('0.2'),eta,r0)),[(mpf(0),mpf(0)),k_from_r0(a,b,r0)])
cases['A EE+']=(coin_from_K(a,b,classA(a,b,mpf('1.1'),mpf('0.8'),mpf('0.3'),mpf('0.4'),eta,r0)),[(mpf(0),mpf(0)),k_from_r0(a,b,r0)])
cases['A EE-']=(coin_from_K(a,b,classA(a,b,mpf('0.7'),mpf('0.6'),mpf('0.2'),mpf('0.9'),eta,r0)),[(mpf(0),mpf(0)),k_from_r0(a,b,r0)])
cases['B']=(coin_from_K(a,b,classB(mpf('0.9'),[mpf('0.8'),mp.mpc('0.5','0.9')],mp.mpc('0.3','-0.4'),mpf('0.8'),r0)),[(mpf(0),mpf(0)),k_from_r0(a,b,r0)])
K,k2,cp=classC0(a,b,mpf('0.7'),mpf('0.8'),mpf('0.45'),mp.mpc('0.3','0.5'),mp.mpc('-0.4','0.35'),mpf('0.6'))
cases['C0']=(coin_from_K(a,b,K),[(mpf(0),mpf(0)),k2])
if __name__=="__main__":
    for nm,(C,ks) in cases.items():
        dat,V,F,ds,als,S0=predicted(C,ks)
        print(nm,' unitarity %s'%mp.nstr(mp.mnorm(C*H(C)-mp.eye(4)),3))
        for (u,Hs,du,res,bal),d,al,k in zip(dat,ds,als,ks):
            print('   k=(%s,%s) residual %s balance %s det H=%s d=%s |alpha|=%s'%(mp.nstr(k[0],6),mp.nstr(k[1],6),mp.nstr(res,2),mp.nstr(max(bal),2),mp.nstr(mp.det(Hs),6),mp.nstr(d,6),mp.nstr(mp.mnorm(al,'f'),6)))
