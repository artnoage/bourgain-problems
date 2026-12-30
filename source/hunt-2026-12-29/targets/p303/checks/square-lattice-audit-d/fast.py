"""vectorised periods and all lattice values (T_- and T_+) for coins; auditor's code"""
import numpy as np
from walk import *
from t4 import TS_x,TS_c,TS_w
def agmv(a,b,n=9):
    for _ in range(n): a,b=(a+b)/2,np.sqrt(a*b)
    return a
def per(q,theta,pos):
    w=np.exp(1j*theta); I,J=IJ(quartic(q,w)); g2=(I/12/w**4).real; g3=(J/432/w**6).real; D=g2**3-27*g3**2
    if pos:
        r=np.sqrt(np.maximum(g2,1e-300)/12); c=np.clip(abs(g3)/(8*r**3),-1,1); e=2*r*np.cos(np.arccos(c)/3)*np.where(g3>=0,1,-1)
    else:
        s=np.where(g3>=0,1,-1); u=np.cbrt(abs(g3)/8+np.sqrt(np.maximum(-D,0)/1728)); e=s*(u+g2/(12*u))
    for _ in range(2):
        f1=12*e*e-g2; e=np.where(abs(f1)>1e-9,e-(4*e**3-g2*e-g3)/np.where(abs(f1)>1e-9,f1,1),e)
    De=np.maximum(abs(D)/(16*(3*e*e-g2/4)**2),1e-300)
    if pos:
        dl=np.sqrt(De); p=e>0
        e13=np.where(p,1.5*e+dl/2,-1.5*e+dl/2); e12=np.where(p,1.5*e-dl/2,dl); e23=np.where(p,dl,-1.5*e-dl/2)
        e12=np.maximum(e12,1e-300); e23=np.maximum(e23,1e-300)
        return np.pi/agmv(np.sqrt(e13),np.sqrt(e12)),np.pi/agmv(np.sqrt(e13),np.sqrt(e23)),D
    a=3*e; b=np.sqrt(np.maximum(3*e*e-g2/4,1e-300)); p=a>0
    big=2*b+abs(a); small=De/big; pl=np.where(p,big,small); mi=np.where(p,small,big)
    return 2*np.pi/agmv(2*np.sqrt(b),np.sqrt(pl)),2*np.pi/agmv(2*np.sqrt(b),np.sqrt(mi)),D
sy={'N':0.,'O-':.5,'O+':.5,'D-':1.,'D+':1.,'G':1.}; sx={'N':1.,'O-':.5,'O+':.5,'D-':1.,'D+':1.,'G':0.}
# graded composite Gauss mesh (robust against near singularities)
_x,_w=np.polynomial.legendre.leggauss(12)
_br=np.concatenate([[0],0.5*2.0**-np.arange(24,-1,-1.)]); _br=np.concatenate([_br,1-_br[::-1][1:]]); _br=np.unique(np.concatenate([_br,np.linspace(.25,.75,7)[1:-1]]))
GX=np.concatenate([_br[j]+(_br[j+1]-_br[j])*(_x+1)/2 for j in range(len(_br)-1)]); GW=np.concatenate([(_br[j+1]-_br[j])*_w/2 for j in range(len(_br)-1)])
def data(C,ph=None,mesh='ts'):
    """all arcs: integrals of omega_I, omega_R; hidden values; choose the parse with vanishing closure"""
    q=qarr(C); cr=crit(C)
    if any(c[1] is None for c in cr): return None
    W=word(cr); th=[a for a,_ in W]; L=''.join(l for _,l in W); n=len(th)
    if n<8 or n%2: return None
    best=None; X,Wt=(TS_x,TS_w) if mesh=='ts' else (GX,GW)
    for ph in ([ph] if ph else parse(L)):
        AI=np.zeros(n);MI=np.zeros(n);AR=np.zeros(n);MR=np.zeros(n); ln=np.zeros(n)
        for k in range(n):
            a=th[k]; l=th[(k+1)%n]+(2*np.pi if k==n-1 else 0)-a; ln[k]=l
            oR,oI,D=per(q,a+l*X,ph[k][0]!='O')
            AI[k]=l*(Wt*oI).sum(); MI[k]=l*l*(Wt*(1-X)*oI).sum(); AR[k]=l*(Wt*oR).sum(); MR[k]=l*l*(Wt*(1-X)*oR).sum()
        clo=0; hid={}
        for typ,sz,A,M in (('N',sy,AI,MI),('G',sx,AR,MR)):
            Ns=[k for k in range(n) if ph[k]==typ]
            if len(Ns)!=2: clo=9; break
            val=0; mean=0; v={}
            for i in range(n):
                kk=(Ns[0]+i)%n
                if ph[kk]==typ: sg=-1 if i==0 else 1; v[kk]=val
                s=2*sg*sz[ph[kk]]; mean+=val*ln[kk]+s*M[kk]; val+=s*A[kk]
            clo=max(clo,abs(val)); mean/=2*np.pi
            for k in Ns: hid[k]=v[k]-mean
        if best is None or clo<best['clo']: best=dict(clo=clo,L=L,ph=ph,th=th,AI=AI,AR=AR,hid=hid,len=ln,cr=cr,q=q)
    return best
def runs(d):
    """T_- triples (a,b,c,z) around the N phases, T_+ triples around the G phases; None where the sphere does not exist"""
    n=len(d['L']); L=d['L']; out={'N':[],'G':[]}
    for typ,A,let in (('N',d['AI'],'s'),('G',d['AR'],'e')):
        for k in range(n):
            if d['ph'][k]!=typ: continue
            a=A[(k-1)%n] if L[(k-1)%n]==let else None
            c=A[(k+1)%n] if L[(k+2)%n]==let else None
            out[typ].append((a,A[k],c,abs(d['hid'][k]),k))
    return out
def Vq4(T):
    t=[2*z+a+2*b+c for a,b,c,z,k in T]; tt=sum(t)/2
    return tt*tt/2-sum((a+2*b+c)**2/4+(a*a+c*c)/2 for a,b,c,z,k in T),t[0]-t[1]
if __name__=='__main__':
    import pickle,time
    from vol import V
    Q=pickle.load(open('q4coins.pkl','rb')); t0=time.time(); m=0; mm=0
    for s,C,T,L in Q[:60]:
        d=data(C); r=runs(d); Vm,dm=Vq4(r['N']); 
        ok=all(x is not None for t in r['G'] for x in t)
        Vp,dp=Vq4(r['G']) if ok else (np.nan,np.nan)
        m=max(m,abs(Vp/Vm-1) if ok else 0,abs(dm),abs(dp) if ok else 0,d['clo'])
    print('time per coin',(time.time()-t0)/60,'max deviation (V_+ = V_-, t1=t2 on both sides, closure):',m)
