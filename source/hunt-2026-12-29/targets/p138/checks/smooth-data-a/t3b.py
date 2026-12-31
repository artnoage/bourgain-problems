# where does the third inequality of Lemma S.1(a) begin to hold? (dependence on C_*, alpha_* only) 
import mpmath as mp
mp.mp.dps=40
q=mp.mpf(10)**8; M0=mp.mpf(10)**15; ln2=mp.log(2)
def okm(m0,Cs,al,N=4000):
    m=mp.mpf(m0)
    for n in range(N):
        MM=Cs*(1+3*m/q*ln2)**al
        if MM*(mp.log(MM,2)+n+7)>mp.mpf(10)**-5*m: return False
        m=mp.ceil(m*1001/1000)
    return True
for Cs in (M0,1000*M0):
    for al in ('0','0.25','0.5','0.75','0.9','0.95','0.98'):
        a=mp.mpf(al)
        e=20
        while not okm(mp.mpf(10)**e,Cs,a,300): e+=1
        print("C_*=%s alpha_*=%s: holds from about m_0=1e%d"%(mp.nstr(Cs,2),al,e))
