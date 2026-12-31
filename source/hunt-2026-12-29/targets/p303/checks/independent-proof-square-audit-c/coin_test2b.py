from coin_test2 import *
with Pool(8) as pool:
    for nm,rad,KR,N in [('A SS+','0.008',9,26000),('A EE-','0.004',9,52000)]:
        C,ks=cases[nm]; dat,V,F,ds,als,S0p=predicted(C,ks); t0=time.time()
        R0,S0,S1,res=run(nm,mpf(rad),KR,N,pool)
        a12=als[0]+als[1]
        print(nm,' rad',rad,' fit residual %s  |S0-sum d u u^*|=%s (size %s)  |S0 F|=%s  |F^*S1F-(al1+al2)|=%s (size %s)  [%.0fs]'%(mp.nstr(res,2),mp.nstr(mp.mnorm(S0-S0p,'f'),3),mp.nstr(mp.mnorm(S0p,'f'),4),
           mp.nstr(mp.mnorm(S0*F,'f'),2),mp.nstr(mp.mnorm(H(F)*S1*F-a12,'f'),3),mp.nstr(mp.mnorm(a12,'f'),4),time.time()-t0)); sys.stdout.flush()
