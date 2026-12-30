import math
from n2b_adversary import seq, check
def simulate(J,C0,eta,rho0,k0,d,frac=0.5):
    S={J}; seqs={J:seq(J,eta,C0)}; G=sorted(seqs[J])
    def pplus(y): return min(p for p in S if p>y)
    def zz(y): return min(w for w in seqs[pplus(y)] if w>y)
    K=1.0001*rho0*k0
    def gap_near(G,pos,hi,need):
        best=None
        for i in range(len(G)-1):
            if G[i+1]<=hi and G[i+1]-G[i]>=need+1e-9:
                c=abs(G[i]-pos)
                if best is None or c<best[0]: best=(c,G[i])
        return None if best is None else best[1]
    ys=gap_near(G,J*frac,J,K/d)
    if ys is None: return 0,1,len(G),''
    k={y:(K if y<=ys else 0.0) for y in G}; check(G,k,d,k0)
    steps=0; types=''; lens=[]
    while True:
        jumps=[(zz(y),y) for y in G if y<J and k[y]>max(2*k[zz(y)],rho0*k0)]
        if not jumps: break
        z,y=max(jumps); assert z-y>C0 and z not in S,(z,y,k[z],k[y],types)
        lens.append(z-y)
        S=S|{z}; seqs[z]=seq(z,eta,C0); Gn=sorted(set(G)|set(seqs[z])); steps+=1
        low=k[z]; Kc=k[y]; new={x:k[x] for x in G if x>=z}
        # S: lowest gap in (y,z)
        ys=None
        for i in range(len(Gn)-1):
            if Gn[i]>=y and Gn[i+1]<=z and Gn[i+1]>y and Gn[i+1]-Gn[i]>=(Kc-low)/d+1e-9:
                if Gn[i]==y and Gn[i+1]>=z: continue
                ys=Gn[i]; break
        if ys is not None:
            types+='S'
            for x in Gn:
                if x<z: new[x]=max(k.get(x,0.0),Kc) if x<=ys else low
        else:
            Kn=2.0001*Kc; ys2=gap_near(Gn,y*frac,y,(Kn-Kc)/d) if Kn<=k0 else None
            for x in Gn:
                if x<z: new[x]=max(k.get(x,0.0),min(Kc,low+d*(z-x)))
            if ys2 is not None:
                types+='D'
                for x in Gn:
                    if x<=ys2: new[x]=max(new[x],Kn)
        k=new; G=Gn; check(G,k,d,k0)
    return steps,len(S),len(G),types
for eta in (0.05,0.1,0.24):
    for rho0 in (0.05,0.2):
        for J in (10**4,10**6,10**8,10**10):
            d=3; k0=40/rho0
            best=max((simulate(J,1,eta,rho0,k0,d,f) for f in (0.3,0.5,0.7,0.9)),key=lambda r:r[0])
            print("eta",eta,"rho0",rho0,"J",J,"steps",best[0],"#G",best[2],best[3],"bound",round((3+math.log(2/rho0)/math.log(5/3))*(2+math.log(J)/math.log(1/eta)),1))
