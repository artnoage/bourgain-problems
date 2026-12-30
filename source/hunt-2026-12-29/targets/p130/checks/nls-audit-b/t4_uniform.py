# Uniformity in N of the bracket estimate for terms  sum_k I_k y_k f_k(theta) with f_k NOT decaying in k,
# together with couplings of high and low modes. Ratio [[{G,F}]]_sig / ([[F]]_{sig+d}[[G]]_{sig+d}) * d^2 .
exec(open('t2_norms.py').read().split("bad=0; T=0")[0])
random.seed(3)
mp.mp.dps=60
def unit(N,ks):
    e=[0]*N
    for k,c in ks: e[k]+=c
    return tuple(e)
for N in (2,4,8,16,24):
    M=60
    I=[mp.mpf(random.uniform(.5,1))*mp.mpf(j+1)**(-M) for j in range(N)]
    S=Sys(N,I,[mp.mpf(j+1) for j in range(N)],[mp.mpf(j+1)**3 for j in range(N)])
    z=(0,)*N
    def diagterm(rng):
        F={}
        for l in rng:
            for k in range(N):
                F[(l,unit(N,[(k,1)]))]=I[k]*mp.mpc(random.uniform(-1,1),random.uniform(-1,1))
        return F
    ls=[unit(N,[(0,1),(1,-1)]),unit(N,[(0,2),(1,-2)])]
    if N>2: ls.append(unit(N,[(0,1),(2,-1)]))
    F=diagterm(ls); G=diagterm(ls)
    # nondiagonal couplings  I_a^{1/2} I_b^{1/2} a^{-40} cos(theta_a-theta_b)
    for a in range(1,N):
        for b in range(a):
            c=mp.sqrt(I[a]*I[b])*mp.mpf(a+1)**(-40)*mp.sqrt(I[a]/I[b])
            G[(unit(N,[(a,1),(b,-1)]),z)]=c*random.uniform(-1,1)
            F[(unit(N,[(a,1),(b,-1)]),unit(N,[(a,1)]))]=c*random.uniform(-1,1)
    d=mp.mpf('.25'); sig=mp.mpf('.5')
    R=S.pb(G,F)
    print(N,"terms",len(F),len(G),len(R)," [[F]]=",mp.nstr(S.ham(F,sig+d),5)," [[G]]=",mp.nstr(S.ham(G,sig+d),5)," ratio*d^2=",mp.nstr(S.ham(R,sig)/(S.ham(F,sig+d)*S.ham(G,sig+d))*d**2,5))
