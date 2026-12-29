for q in [3,5,7,9,11,13,17,19,23,25,29,31,49,121,143,169,1331] do
  A:=[[2,3],[1,2]]; B:=[[5,24],[1,5]];
  vecs:=fail;
  R:=Integers mod q; o:=One(R);
  if q<200 then
    v:=Filtered(Cartesian([0..q-1],[0..q-1]),x->Gcd(x[1],x[2],q)=1); Sort(v);
    mk:=m->PermList(List(v,x->PositionSorted(v,[(x[1]*m[1][1]+x[2]*m[2][1]) mod q,(x[1]*m[1][2]+x[2]*m[2][2]) mod q])));
    H:=Group(mk(A),mk(B));
    full:=q^3*Product(Set(Factors(q)),p->(1-1/p^2));
    Print("q=",q," |<A,B> mod q|=",Size(H)," |SL_2(Z/q)|=",full," index=",full/Size(H),"\n");
  fi;
od;
QUIT;
