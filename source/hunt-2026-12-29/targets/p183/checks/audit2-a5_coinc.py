"""Audit of Prop. 7.1/Theorem 4: exhaustive search for ALL complex parameters (E,lambda), lambda!=0, at which two different
words of the same length k<=KMAX coincide.  Variables a=E-lambda=tr A_+, b=E+lambda=tr A_-; lambda!=0 <=> a!=b.
Step 1 (Singular): minimal associated primes of (W_w - W_w') : (a-b)^infinity for all pairs with different first and last letter."""
import subprocess, itertools, sys, re, json, os
KMAX=int(sys.argv[1]) if len(sys.argv)>1 else 7
def singular(cmds):
    r=subprocess.run(["Singular","-q","--no-warn"],input=cmds,capture_output=True,text=True); return r.stdout
def canon(w1,w2):
    """symmetries that map relations to relations at related parameters: swap of the pair, letter swap (a<->b), reversal (transpose)"""
    out=[]
    sw=lambda w: ''.join('b' if c=='a' else 'a' for c in w)
    for x,y in ((w1,w2),(w1[::-1],w2[::-1])):
        for s,t in ((x,y),(sw(x),sw(y))):
            out+= [(s,t),(t,s)]
    return min(out)
allprimes={}
for k in range(2,KMAX+1):
    pairs=set()
    for w1 in itertools.product('ab',repeat=k):
        for w2 in itertools.product('ab',repeat=k):
            if w1[0]!=w2[0] and w1[-1]!=w2[-1] and w1<w2:
                pairs.add(canon(''.join(w1),''.join(w2)))
    pairs=sorted(pairs)
    code='LIB "primdec.lib"; LIB "elim.lib"; option(redSB); ring r=0,(a,b),lp; short=0;\nmatrix Ma[2][2]=a,-1,1,0; matrix Mb[2][2]=b,-1,1,0; matrix P[2][2]; matrix Q[2][2]; ideal I; ideal J; list L; int i;\n'
    for w1,w2 in pairs:
        code+="P=%s; Q=%s; I=ideal(P-Q); J=sat_with_exp(I,ideal(a-b))[1]; if (reduce(1,std(J))!=0) { L=minAssGTZ(J); for(i=1;i<=size(L);i++){ print(\"PRIME %s %s \"+string(dim(std(L[i])))+\" : \"+string(std(L[i])));} }\n"%('*'.join('M'+c for c in w1),'*'.join('M'+c for c in w2),w1,w2)
    code+='quit;\n'
    out=singular(code)
    n=0
    for line in out.splitlines():
        m=re.match(r"PRIME (\w+) (\w+) (\d) : (.*)",line)
        if m:
            key=(int(m[3]),m[4].replace(' ','')); n+=1
            allprimes.setdefault(key,(k,m[1],m[2]))
        elif 'error' in line.lower() or '?' in line: print("SINGULAR:",line)
    c1=sum(1 for x in allprimes if x[0]==1); c0=sum(1 for x in allprimes if x[0]==0)
    print(f"length {k}: {len(pairs)} pairs mod symmetry, {n} prime components found; so far distinct curves {c1}, distinct point orbits {c0}",flush=True)
json.dump([[d,g,*v] for (d,g),v in allprimes.items()],open(f'a5_primes_{KMAX}.json','w'))
print("curves (first seen):")
for (d,g),v in sorted(allprimes.items(),key=lambda t:(t[1][0],len(t[0][1]))):
    if d==1: print("  ",v,g)
