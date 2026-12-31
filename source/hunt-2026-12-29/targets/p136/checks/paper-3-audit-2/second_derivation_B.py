# Second derivation of Lemma 3.2 under (DC): claims x<=9 b^2 (opposite signs of q1,q2) and b<=36 y; hence x<=324 b y.
# d=1, degrees 6 and 8, exhaustive: all n,m with sum n=sum m, sum n^2=sum m^2, no common index, |index|<=X (translation NOT divided out).
import itertools, collections
def test(j,X):
    D=collections.defaultdict(list)
    for t in itertools.combinations_with_replacement(range(-X,X+1),j):
        D[(sum(t),sum(a*a for a in t))].append(t)
    mby=mxb=mxby=0; cnt=0
    for L in D.values():
        for A,B in itertools.combinations(L,2):
            if set(A)&set(B): continue
            q=sorted([(abs(a),1) for a in A]+[(abs(a),-1) for a in B],reverse=True)
            x,b,y=q[0][0],q[2][0],q[3][0]; cnt+=1
            assert y>=1 and 7*q[1][0]>=x and b<=36*y and x<=9*b*b and x<=324*b*y
            mby=max(mby,b/y); mxb=max(mxb,x/b**2); mxby=max(mxby,x/(b*y))
    print("d=1 degree %d |index|<=%d: %d resonances; max |q3|/|q4|=%.3f, max x/b^2=%.3f, max x/(b y)=%.3f"%(2*j,X,cnt,mby,mxb,mxby),flush=True)
test(3,40); test(4,16)
