# Exact check of Lemma 4.2 for prime powers: degrees of the irreducible characters of SL_2(Z/p^r)
# that have no vectors fixed by K = ker(SL_2(Z/p^r) -> SL_2(Z/p^(r-1))).
# The group acts faithfully on the primitive vectors of (Z/q)^2.
CheckQ := function(p,r)
  local q,vecs,idx,mk,s,t,G,irr,cl,K,gensK,sizes,new,x,deg,expect,minnew,D,tot,fix,i,cols,e12,e21,h,odd,z,even;
  q:=p^r;
  vecs:=Filtered(Cartesian([0..q-1],[0..q-1]),v->Gcd(v[1],v[2],p)=1);
  Sort(vecs);
  mk:=function(m)   # row vectors times matrix
    return PermList(List(vecs,v->PositionSorted(vecs,[(v[1]*m[1][1]+v[2]*m[2][1]) mod q,(v[1]*m[1][2]+v[2]*m[2][2]) mod q])));
  end;
  s:=mk([[1,1],[0,1]]); t:=mk([[1,0],[1,1]]);
  G:=Group(s,t);
  if Size(G)<>p^(3*r-2)*(p^2-1) then Print("SIZE MISMATCH\n"); fi;
  if r=1 then K:=G; else
    e12:=mk([[1,p^(r-1)],[0,1]]); e21:=mk([[1,0],[p^(r-1),1]]);
    h:=mk([[1+p^(r-1),0],[0,(1-p^(r-1)) mod q]]);
    K:=Group(e12,e21,h);
    if Size(K)<>p^3 then Print("K SIZE MISMATCH ",Size(K),"\n"); fi;
    if NormalClosure(G,Group(e12))<>K then Print("NORMAL CLOSURE of u(p^(r-1)) IS NOT K\n"); else Print("normal closure of u(p^(r-1)) = K: ok; "); fi;
  fi;
  irr:=Irr(G);
  cl:=ConjugacyClasses(G);
  # sum over K of chi = |K| * dim of K-fixed vectors, exactly
  cols:=List(cl,c->0);
  if r=1 then cols:=List(cl,Size); else
    for i in [1..Length(cl)] do
      if Representative(cl[i]) in K then cols[i]:=Size(cl[i]); fi;
    od;
    if Sum(cols)<>Size(K) then Print("K CLASS SUM MISMATCH\n"); fi;
  fi;
  z:=mk([[q-1,0],[0,q-1]]);
  new:=Filtered(irr,chi->Sum([1..Length(cl)],i->cols[i]*chi[i])=0);
  deg:=Collected(List(new,chi->chi[1]));
  odd:=Collected(List(Filtered(new,chi->(z^chi)=(-chi[1])),chi->chi[1]));
  even:=Collected(List(Filtered(new,chi->(z^chi)=chi[1]),chi->chi[1]));
  D:=p^(r-1)*(p-1)/2;
  minnew:=Minimum(List(new,chi->chi[1]));
  tot:=Sum(new,chi->chi[1]^2);
  Print("q=",p,"^",r," |G|=",Size(G)," #irr=",Length(irr)," #new=",Length(new)," new degrees [deg,mult]=",deg,"\n");
  Print("    odd under -e: ",odd,"  even: ",even,"\n");
  Print("    min new degree=",minnew,"  bound D_q=p^(r-1)(p-1)/2=",D," holds: ",minnew>=D,
        "  sum deg^2 over new = |G_q|-|G_(q/p)| : ",tot=Size(G)-(p^(3*(r-1)-2+2*0)*(p^2-1))*SignInt(r-1)-(1-SignInt(r-1)),"\n");
  if r>=2 then
    expect:=Collected(Concatenation(List([1..p^(r-2)*(p-1)^2/2],i->p^(r-1)*(p+1)),List([1..p^(r-2)*(p^2-1)/2],i->p^(r-1)*(p-1)),List([1..4*p^(r-1)],i->p^(r-2)*(p^2-1)/2)));
    Print("    agrees with the classical list p^(r-1)(p+-1), p^(r-2)(p^2-1)/2: ",expect=deg,"\n");
  fi;
end;
for pr in [[5,1],[7,1],[11,1],[13,1],[17,1],[19,1],[23,1],[3,2],[5,2],[3,3],[7,2],[3,4],[5,3],[11,2]] do
  CheckQ(pr[1],pr[2]);
  Print("    time ",Runtime(),"\n");
od;
QUIT;
