from standing import *
for f in ([mpf(1)],[mpf(-1)]):
    lo,hi=mpf('0.13'),mpf('0.15')     # t with I_1=m=0.01
    for _ in range(60):
        mid=(lo+hi)/2
        if standing(mid,f)[0]<mpf('0.01'): lo=mid
        else: hi=mid
    m,Om,U,V=standing(lo,f)
    q=(2,11,5,10); w=[nu(j,Om,U,V) for j in q]; s=w[0]+w[1]-w[2]-w[3]
    main=-(mpf(1)/8)*m**2*sum(e*G1(j) for e,j in zip((1,1,-1,-1),q))
    print("f=",mp.nstr(f[0],2),"y: I_1=",mp.nstr(m,8)," kappa.omega=",mp.nstr(s,10)," (3.19) gives",mp.nstr(main,10)," kappa.omega/I_1^2=",mp.nstr(s/m**2,10))
