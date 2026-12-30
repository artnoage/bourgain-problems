# Sharpness of the exponent in Lemma 4.6(c) under (4.10).
# J=1, l_low=e_1 (so |c_low|=1<=K_n), high part e_a-e_{a+1} (charge 0, momentum p_1=-1), a>=2,
# omega_j=j+v_j; v_1 in [-h,h]; for the high modes v_j is frozen near (-1)^j/(5j) (tau_j negligible, allowed by (4.9)).  Then D_inf=omega_1-1=v_1 is uniform in [-h,h], h=2^-m, and
# D_l = v_1 + (-1)^a (1/(5a)+1/(5(a+1))).
# (For charge +-2 the class is small when |c_low|<=K_n, because a+b=|p_1| is at most about K_n J_n; so charge 0 is the critical case.)
def union(iv):
    iv.sort(); tot=0; cur=None
    for a,b in iv:
        if cur is None or a>cur[1]:
            if cur: tot+=cur[1]-cur[0]
            cur=[a,b]
        else: cur[1]=max(cur[1],b)
    return tot+(cur[1]-cur[0] if cur else 0)
for m in (3,4):
    h=2.0**-m
    for e in (12,16,20,24,28,32):
        chi=2.0**-e; amax=int(40/chi**.5)+1
        out=[]
        for f in (1,2):          # f=1: |D_l|<chi (what "bad" asks for at the centre), f=2: |D_l|<2chi (what the proof estimates)
            iv=[]
            for a in range(2,amax+1):
                s=(-1)**a*(1/(5*a)+1/(5*(a+1)))
                lo=max(-h,-s-f*chi); hi=min(h,-s+f*chi)
                if lo<hi: iv.append((lo,hi))
            iv.append((-f*chi,f*chi))
            out.append(union(iv)/(2*h)/(2**m*chi**.5))
        print("m=%d chi=2^-%d  P(exists l: |D_l|<chi), P(..<2chi), divided by 2^m chi^(1/2): %.3f, %.3f ; text 16, second derivation 8"%(m,e,*out))
