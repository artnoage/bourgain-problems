# Lemma 5.4' (u pure, v free) in the linked model: u in a G0-block (p-sphere C), v in a G1-block ((p+1)-sphere Sig).
# Checks the formulas of the mirrored proof written in AUDIT.md: t(L)=O_l^{-1}span(a_j^L) at y_{c'}, n(x*,L)=R_{y_{c'}(L)-x*}t(L) at x_{c'},
# P(z')=(O_k span(b_1..b_p,b'))^perp contains n(p_k,L); [y] in (O_m W)^perp; plane with value W at y_v has the value P^perp at x_{c'}.
import sys, random
sys.argv=[sys.argv[0]]+(sys.argv[1:] or ['2'])
exec(open(sys.path[0]+'/group_model.py').read().split("for (kB,kA) in")[0])
def words(typ,k,after=None,before=None):
    while True:
        w=redword(typ,k)
        if after is not None and w[0][0]==after[0] and w[0][1]==after[1] and w[0][2]==-after[2]: continue
        if before is not None and w[-1][0]==before[0] and w[-1][1]==before[1] and w[-1][2]==-before[2]: continue
        return w
def runm(kl,kk,j):
    # bold l = (A-word of length kl) + j letters B ; bold k = B-word
    B0=words('B',kk+j); lw=words('A',kl)+B0[:j]; kw=B0[j:]
    l=El(lw); k=El(kw); m=El(lw+kw)
    def left(first):   # l^ : ...A-letters, with prescribed last letter different (long chords)
        return El(words('B',1)+words('A',2,before=first)+[first])
    lasts=[g for g in [('A',i,s) for i in range(3) for s in (1,-1)] if not (g[1]==lw[0][1] and g[2]==-lw[0][2])]
    random.shuffle(lasts)
    Ls=[left(lasts[i%len(lasts)]) for i in range(p+3)]
    Ls=[(act(El(redword('B',2)+redword('A',1)).M,[rnd() for _ in range(d)]),x) for x in Ls]
    firsts=[g for g in [('B',i,s) for i in range(3) for s in (1,-1)] if not (g[1]==kw[-1][1] and g[2]==-kw[-1][2])]
    random.shuffle(firsts)
    Rs=[El([firsts[i%len(firsts)]]+words('B',2,after=firsts[i%len(firsts)])+redword('A',2)) for i in range(p+3)]
    yu=[act(x.Mi,y) for y,x in Ls]; xv=[R.p for R in Rs]
    a=[sub(J(sub(yu[i],m.p)),J(sub(yu[0],m.p))) for i in range(1,len(yu))]
    b=[sub(J(sub(xv[i],m.q)),J(sub(xv[0],m.q))) for i in range(1,len(xv))]
    W=orth(b[:p+1]); Y=orth(a[:p]); OW=orth([Oap(m.O,h) for h in W])
    print(f'p={p}, |l|={len(lw)}, |k|={len(kw)}: ||P_(O_m W)P_[y]||={f(ov(Y,OW))}; dist of all chords b from W: {f(max(nrm(sub(x,proj(W,x))) for x in b))}')
    # c' = time after bold l
    aL=[sub(J(sub(yu[i],l.p)),J(sub(yu[0],l.p))) for i in range(1,p+1)]
    t=orth([OTap(l.O,h) for h in aL]); yc=act(l.Mi,yu[0])
    n_=orth([refl(sub(yc,k.p),h) for h in t])
    bL=[sub(J(sub(xv[i],k.q)),J(sub(xv[0],k.q))) for i in range(1,p+2)]
    Pperp=orth([Oap(k.O,h) for h in bL]); P=comp(Pperp)
    print('   n(p_k,L) in P(z\') up to',f(incl(n_,P)),';  value at x_c\' of the plane with value W at y_v versus P^perp:',f(incl(orth([Oap(k.O,h) for h in W]),Pperp)))
    BB=orth(SPH_p); w=list(vv(yc)); print('   distance of x_c\' from C:',f(nrm(sub(list(vv(k.p)),proj(BB,list(vv(k.p)))))),' distance of y_c\' from C:',f(nrm(sub(w,proj(BB,w)))))
for args in ((5,5,0),(5,5,1),(6,6,0)): runm(*args)
