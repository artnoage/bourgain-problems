"""symmetric coins: phase type at levels on the circle whose critical points are all non-real (Lemma 6.1(b): N or G).  auditor's code"""
from t9 import *
from t8 import jet,coef
from walk import parse
rng=np.random.default_rng(12)
for kind in ('P','rot'):
    cnt=Counter(); words=Counter()
    for it in range(int(sys.argv[1])):
        C=norm1(sym(kind,rng)); s=crits(C,rng)
        if len(s)!=16: cnt['not all 16 found']+=1; continue
        m=coef(C); R=[]; NR=[]
        for p in s:
            u=-1j*np.log(p); w=np.angle(p[2]**2)%(2*np.pi)
            if np.abs(np.log(np.abs(p))).max()<1e-7:
                f,g,H=jet(m,u.real.astype(complex)); h=np.linalg.det((-H[:2,:2]/g[2]).real); R.append((w,'s' if h<0 else 'e'))
            elif abs(np.log(abs(p[2])))<1e-7: NR.append(w)
        R.sort(); L=[l for _,l in R]; ph=parse(L); words[len(L)]+=1
        if not ph: cnt['no parse '+''.join(L)]+=1; continue
        for w in NR:
            k=max([i for i in range(len(R)) if R[i][0]<w],default=len(R)-1); cnt['/'.join(sorted({p[k] for p in ph}))]+=1
    print(kind,'phase types at purely non-real levels on the circle',dict(cnt),'numbers of real critical points',dict(words))
