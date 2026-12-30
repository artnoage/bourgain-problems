# Run it in the folder of check_prop9b.py. Tail of R(x)/R(b) in the Monte Carlo run of check_prop9b.py: measure{R(b)<=delta R(x)} against 2 pi delta^2 (2.2)
import numpy as np
src=open('check_prop9b.py').read()
exec(src[:src.index("for lam in (1.0, 4.0):")])
rng=np.random.default_rng(99)
for left in ('zero','random','const'):
    for m in (4,8):
        acc={d:0.0 for d in (1,0.3,0.1,0.03,0.01,0.003)}; mn=9; sec=[]
        for rep in range(6):
            r,w=run(4.0,16,m,300,left)
            for d in acc: acc[d]+=w[r<=d].sum()/6
            mn=min(mn,r.min()); sec.append(np.sum(w/r**2))
        print(left,m,"ratio measure/(2 pi d^2):",{d:round(acc[d]/(2*np.pi*d*d),3) for d in acc},"min r %.1e"%mn,"2nd moment estimates",np.round(sec,2))
