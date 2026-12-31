# Second derivation of (4.9) for the new Lemma 5.3: with Rt_j := a_j/(50 u_n(w)) for ALL j in Lambda_n
#  (i) Rt_{j'} <= A^{-2eps} Y_n^2 r^{Mn} Rt_j  for w' >= w/r  (all j,j' in Lambda_n),
#  (ii) Rt_{j'} >= (1/50) 2^{-g m_n} for close j'   (since u_n(w')=2^{-1.2 m}w'^{-q} there)
# => R_{j'} <= 50*2^{g m_n} A^{-2eps} Y_n^2 r^{Mn} R_j.   log2 arithmetic, random L and extreme s
import mpmath as mp, random
mp.mp.dps=50
src=open('t5_lemma53.py').read().split("nv=0; cnt=0;")[0]
exec(src)
random.seed(101)
def lu(m,x): return max(-mp.mpf('1.2')*m-q*x,-mp.mpf('2.4')*m)
bad=[0,0,0];cnt=0;mins=[mp.inf]*3
for trial in range(3000):
    al=mp.mpf(random.choice([0,0.3,0.5,0.8,0.9])); Cs=M0*mp.mpf(random.choice([1,1,10,1000]))
    m0=mp.floor(mp.mpf(10)**random.uniform(9.5,30)); mn=m0
    for _ in range(random.choice([0,1,5,50,500])): mn=mp.ceil(mn*1001/1000)
    lA=-(mp.mpf('0.99')*m0+random.choice([2,2.3,2.7,3])); lY=3*mn/q
    L=randL(Cs,al,3*lY*ln2); Mn=Cs*(1+lY*ln2)**al
    pts=[mp.mpf(0),lY]+[lY*mp.mpf(random.random())**random.choice([1,3,8]) for _ in range(12)]
    def data(lw,x):
        ls=(eps*lA-mp.mpf('1.1')*lw)*(1-x)+(-eps*lA+mp.mpf('0.1')*lw)*x
        la=lA-L.val(lw*ln2)/ln2+ls
        return la, la-mp.log(50,2)-lu(mn,lw), la>=-(mp.mpf('1.2')+g)*mn-q*lw
    D=[(lw,)+data(lw,mp.mpf(x)) for lw in pts for x in (0,1,random.random())]
    for (w,la,Rt,cl) in D:
        if cl:
            v=Rt+mp.log(50,2)+g*mn; mins[1]=min(mins[1],v/mn); bad[1]+= v<-mp.mpf(10)**-20*mn
        for (w2,la2,Rt2,cl2) in D:
            lr=max(mp.mpf(1),w-w2)           # smallest admissible log2 r (r>=2, w' >= w/r)
            cnt+=1
            v=-2*eps*lA+2*lY+Mn*lr+Rt-Rt2; mins[0]=min(mins[0],v/mn); bad[0]+= v<0
            R=mp.mpf(0) if cl else Rt; R2=mp.mpf(0) if cl2 else Rt2
            v=mp.log(50,2)+g*mn-2*eps*lA+2*lY+Mn*lr+R-R2; mins[2]=min(mins[2],v/mn); bad[2]+= v<0
print("pairs",cnt,"violations (i),(ii),(4.9):",bad,"min slack/m_n:",[mp.nstr(x,4) for x in mins])
