# CAS check of the formulas in the proof of Lemma 27.4
import sympy as sp
N=4
R=range(-N,N+1)
dp={n:sp.Symbol(f'dp_{n+N}') for n in R}
dm={n:sp.Symbol(f'dm_{n+N}') for n in R}
s ={n:sp.Symbol(f's_{n+N}') for n in R}
for site in ('d','p','q'):
    Fd={n:0 for n in R}; Fp={n:0 for n in R}; Fq={n:0 for n in R}
    {'d':Fd,'p':Fp,'q':Fq}[site][0]=1
    Fh={j:Fd[j]-Fp[j]/dp[j]-Fq[j]/dm[j]-Fp[j-1]/dp[j-1]-Fq[j-1]/dm[j-1] for j in range(-N+1,N+1)}
    gd={j:(-Fh[j]/s[j] if Fh[j]!=0 else 0) for j in range(-N+1,N+1)}
    gp={j:((Fp[j]-gd[j]-gd[j+1])/dp[j]) for j in range(-N+1,N)}
    gq={j:((Fq[j]-gd[j]-gd[j+1])/dm[j]) for j in range(-N+1,N)}
    kap={j:1/dp[j]+1/dm[j] for j in R}
    ok=True
    for j in range(-N+2,N-1):
        Hd=-s[j]*gd[j]+gp[j]+gq[j]+gp[j-1]+gq[j-1]-Fd[j]
        claim=-kap[j]*(gd[j]+gd[j+1])-kap[j-1]*(gd[j-1]+gd[j])
        Hp=dp[j]*gp[j]+gd[j]+gd[j+1]-Fp[j]
        Hq=dm[j]*gq[j]+gd[j]+gd[j+1]-Fq[j]
        ok=ok and sp.simplify(Hd-claim)==0 and sp.simplify(Hp)==0 and sp.simplify(Hq)==0
    supp=[('d',j) for j in gd if gd[j]!=0]+[('p',j) for j in gp if sp.simplify(gp[j])!=0]+[('q',j) for j in gq if sp.simplify(gq[j])!=0]
    res=[j for j in range(-N+2,N-1) if sp.simplify(-kap[j]*(gd[j]+gd[j+1])-kap[j-1]*(gd[j-1]+gd[j]))!=0]
    print(site,ok,"support indices:",supp,"residual at d_j, j in",res)
