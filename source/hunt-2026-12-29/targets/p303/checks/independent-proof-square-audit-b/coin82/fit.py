"""Fit of S(t)=int_{-0.05}^{0.05} N^*N ds for one fold coin, both signs of t.
Model: sum_{j=0}^{J} c_j eps^j + sum_{q} d_q eps^{4q} log|t|, eps=|t|^{1/4}.  Expected: d_1=d_2=0, d_3 t^3log|t| coefficient -(3/2)B_3,
d_4: the same analytic function B(t) for both signs."""
import json, sys, pickle, mpmath as mp
mp.mp.dps=150
rows=[json.loads(l) for l in open("results.jsonl")]
def data(sg):
    d=[r for r in rows if r["sg"]==sg]; d.sort(key=lambda r:r["i"])
    t=[mp.mpf(r["t"]) for r in d]; S=[]
    for r in d:
        m=mp.matrix(4,4)
        for q in range(16):
            a,b=r["S"][q]; m[q//4,q%4]=mp.mpc(mp.mpf(a),mp.mpf(b))
        S.append(m)
    return t,S
Bt=pickle.load(open("B3_text.pkl","rb")); B3=mp.matrix(4,4)
for q in range(16): B3[q//4,q%4]=mp.mpc(*Bt[q])
def fit(sg,J,logs):
    t,S=data(sg); n=len(t); cols=[("p",j) for j in range(J+1)]+[("L",q) for q in logs]
    A=mp.matrix(n,len(cols)); eps=[abs(x)**mp.mpf('0.25') for x in t]
    scale=[max(e for e in eps)**(c[1] if c[0]=="p" else 4*c[1]) for c in cols]
    for i in range(n):
        for j,c in enumerate(cols):
            A[i,j]=(eps[i]**c[1] if c[0]=="p" else eps[i]**(4*c[1])*mp.log(abs(t[i])))/scale[j]
    if n>len(cols):
        W=mp.diag([1]*n)
    out={}
    M=A.T*A if n>len(cols) else A
    Ainv=mp.inverse(M)*(A.T if n>len(cols) else 1)
    for q in logs:
        j=cols.index(("L",q)); D=mp.matrix(4,4)
        for i in range(n): D+=S[i]*(Ainv[j,i]/scale[j])
        out[q]=D*(mp.mpf(sg)**q)      # coefficient of t^q log|t|
    return out,n,len(cols)
if __name__=="__main__":
    n_minus=len([r for r in rows if r["sg"]==-1]); n_plus=len([r for r in rows if r["sg"]==1]); print("points: t<0:",n_minus," t>0:",n_plus)
    E=-mp.mpf(3)/2*B3; res={}
    for sg,n in ((-1,n_minus),(1,n_plus)):
        for (J,logs) in (([30,(3,4,5,6,7)]),([28,(1,2,3,4,5,6,7)]),([26,(3,4,5,6)])):
            if J+1+len(logs)>n: print("not enough points for",J,logs); continue
            o,n_,c=fit(sg,J,logs)
            print("sign t:",sg," J=",J," logs",logs," points",n_," unknowns",c)
            for q in logs:
                if q<3: print("   coefficient of t^%d log|t|: norm"%q,mp.nstr(mp.norm(o[q]),5))
            print("   |d_3+(3/2)B_3|/|(3/2)B_3| =",mp.nstr(mp.norm(o[3]-E)/mp.norm(E),5))
            res[(sg,J,logs)]=o
    for key in ((30,(3,4,5,6,7)),(26,(3,4,5,6))):
        a,b=res.get((-1,)+key),res.get((1,)+key)
        if a and b:
            print("same function B(t)? J=",key[0]," |d_4(+)-d_4(-)|/|d_4| =",mp.nstr(mp.norm(a[4]-b[4])/mp.norm(a[4]),5),"  |d_5(+)-d_5(-)|/|d_5| =",mp.nstr(mp.norm(a[5]-b[5])/mp.norm(a[5]),5))
    for sg in (-1,1):
        o=res.get((sg,30,(3,4,5,6,7)))
        if o:
            ev=mp.eigh((o[3]+o[3].H)/2*(-mp.mpf(2)/3),eigvals_only=True); print("sign",sg," eigenvalues of -(2/3)d_3:",[mp.nstr(x,16) for x in ev])
