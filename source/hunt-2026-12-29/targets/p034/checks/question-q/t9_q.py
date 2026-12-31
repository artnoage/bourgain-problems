from collections import defaultdict
def red(y,mod): return tuple(a%m if m else a for a,m in zip(y,mod))
def qi(Q,mod):
    r=len(mod); sums=defaultdict(int); sums[(0,)*r]=1
    for b in Q:
        new=defaultdict(int)
        for x,c in sums.items():
            for k in(-1,0,1): new[red(tuple(a+k*bb for a,bb in zip(x,b)),mod)]+=c
        sums=new
    return sums[(0,)*r]==1
def q_of(T,mod):
    fam=[()]
    for t in T: fam+=[Q+(t,) for Q in fam if qi(Q+(t,),mod)]
    return max(map(len,fam))
