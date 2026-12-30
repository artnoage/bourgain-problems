"""lambda = 0: the order n+1 of the remainder in Lemma 1 is optimal (own program; evidence only).
Sites y-n .. y+n+1; V = b=1 on y-n+1..y, V = a=0 on y+1..y+n; V at the two end sites is free (not in the barrier condition).
Choose V_{y-n} resonant with an eigenvalue of the a-half.  Then a particle that starts at y-n crosses the bond (y,y+1)
completely after the time pi/splitting, and the splitting should be of the size eps^(n+1)/Delta^n.
Since |U| <= Y m_y/8 is small, the remainder R in (1.4) cannot be of a smaller order than eps^(n+1)/Delta^n."""
import mpmath as mp
mp.mp.dps=50
def tri(V,eps):
    m=len(V); H=mp.zeros(m)
    for i in range(m):
        H[i,i]=mp.mpf(V[i])
        if i+1<m: H[i,i+1]=H[i+1,i]=eps
    return H
for n in (1,2,3,4,5):
    row=[]
    for eps in (mp.mpf('0.08'),mp.mpf('0.04'),mp.mpf('0.02')):
        rest=[1]*n+[0]*n+[50]
        E,Q=mp.eigsy(tri(rest,eps)); m=len(rest); best=None
        for l in range(m):
            if abs(E[l])<mp.mpf('0.4'):            # level of the a-half
                v=E[l]-sum(eps**2*Q[0,k]**2/(E[l]-E[k]) for k in range(m) if k!=l)
                E2,Q2=mp.eigsy(tri([v]+rest,eps))
                w=sorted(((Q2[0,i]**2,i) for i in range(m+1)),reverse=True)
                g=abs(E2[w[0][1]]-E2[w[1][1]])
                # largest transfer to the sites right of the bond (y,y+1): two-level formula and exact at t=pi/g
                t=mp.pi/g
                amp=[sum(Q2[x,i]*Q2[0,i]*mp.expjpi(-E2[i]*t/mp.pi) for i in range(m+1)) for x in range(m+1)]
                right=sum(abs(z)**2 for z in amp[n+1:])
                if best is None or g>best[0]: best=(g,right)
        row.append((mp.nstr(best[0]/eps**(n+1),5),mp.nstr(best[1],4)))
    print("n =",n,": (splitting*Delta^n/eps^(n+1), norm right of the bond at t=pi/splitting), eps=0.08,0.04,0.02:",row)
