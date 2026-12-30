import numpy as np, pickle, sys
for f in ('exp01.pkl','pol4.pkl'):
    d=pickle.load(open(f,'rb')); A=d['A']; prof=d['prof']; R=d['R']
    print(f)
    for it in (1,2,3):
        T=R[0]['res'][it]['T']; row=[]
        for l,a in enumerate(A):
            cnt=[];cls=[]
            for r in R:
                s=r['res'][it]; J0=r['J0']; rel=np.maximum(s['Jmax'][:,l]-J0,J0-s['Jmin'][:,l])/J0
                idx=np.where(rel>0.5)[0]; cnt.append(len(idx)); cls.append(0 if len(idx)==0 else 1+np.sum(np.diff(idx)>10))
            row.append((a,np.mean(cnt),np.mean(cls),np.mean(np.array(cnt)==0)))
        print(' T=%g'%T,' '.join('A=%.0e: sites %.3g clusters %.3g P0 %.3f |'%x for x in row))
