# Adversary that maximises the number of steps in the construction of Prop. 4.5 (k_0 << J).
# Heights: consistent with  k(y) <= k(z)+d(z-y) (consecutive levels), monotone, old levels not lowered, levels >= z_i unchanged.
import math
def seq(p,eta,C0):
    w=[p]
    while w[-1]>0:
        g=w[-1]; step=max(C0, C0*math.floor(eta*(p-g)/C0+1e-12)); w.append(max(0,g-step))
    return w
def check(G,k,d,k0):
    for a,b in zip(G,G[1:]):
        assert k[a]<=k[b]+d*(b-a)+1e-6,("Lipschitz",a,b,k[a],k[b])
        assert k[a]>=k[b]-1e-9,("monotone",a,b,k[a],k[b])
        assert k[a]<=k0+1e-6
def simulate(J,C0,eta,rho0,k0,d,verbose=False):
    S={J}; seqs={J:seq(J,eta,C0)}; G=sorted(seqs[J])
    def pplus(y): return min(p for p in S if p>y)
    def zz(y): return min(w for w in seqs[pplus(y)] if w>y)
    K=1.0001*rho0*k0
    def nearest_gap(G,hi,need):
        for i in range(len(G)-2,-1,-1):
            if G[i+1]<=hi and G[i+1]-G[i]>=need+1e-9: return G[i]
        return None
    ys=nearest_gap(G,J,K/d)
    if ys is None: return 0,1,len(G),''
    k={y:(K if y<=ys else 0.0) for y in G}; check(G,k,d,k0)
    steps=0; types=''
    while True:
        jumps=[(zz(y),y) for y in G if y<J and k[y]>max(2*k[zz(y)],rho0*k0)]
        if not jumps: break
        z,y=max(jumps); assert z-y>C0 and z not in S,(z,y,k[z],k[y],types)
        S=S|{z}; seqs[z]=seq(z,eta,C0); Gn=sorted(set(G)|set(seqs[z])); steps+=1
        low=k[z]; Kc=k[y]
        ys=nearest_gap(Gn,z,(Kc-low)/d)
        new={x:k[x] for x in G if x>=z}
        if ys is not None and ys>y:
            types+='S'
            for x in Gn:
                if x<z: new[x]=max(k.get(x,0.0),Kc) if x<=ys else low
        else:
            Kn=2.0001*Kc; ys2=nearest_gap(Gn,y,(Kn-Kc)/d) if Kn<=k0 else None
            # fill the region (y,z) by a Lipschitz ramp from low to Kc
            for x in Gn:
                if x<z: new[x]=max(k.get(x,0.0),min(Kc,low+d*(z-x)))
            if ys2 is not None:
                types+='D'
                for x in Gn:
                    if x<=ys2: new[x]=max(new[x],Kn)
        k=new; G=Gn; check(G,k,d,k0)
    return steps,len(S),len(G),types
if __name__=="__main__":
    for eta in (0.05,0.1,0.24):
        for rho0 in (0.05,0.2):
            for J in (10**4,10**6,10**8):
                d=3; k0=40/rho0
                r=simulate(J,1,eta,rho0,k0,d)
                print("eta",eta,"rho0",rho0,"J",J,"steps",r[0],"#S",r[1],"#G",r[2],r[3],"bound",round((3+math.log(2/rho0)/math.log(5/3))*(2+math.log(J)/math.log(1/eta)),1))
